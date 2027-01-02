"""Idempotent management command to import MBBS competencies from competencies.csv.

Example:
    python manage.py import_competencies /path/to/competencies.csv --dry-run
    python manage.py import_competencies /path/to/competencies.csv

Design guarantees:
- Uses normal ORM saves (never bulk_create) so model ownership and immutability
  guards in learning.models always run.
- Preserves original source code, wording, core flag, and defect flags.
- Never overwrites Competency.source_wording after initial creation.
- --dry-run executes full parsing/validation inside a rolled-back transaction
  and writes zero rows (including zero CurriculumImportLog rows).
"""

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from learning.models import (
    Competency,
    CurriculumEdition,
    CurriculumImportLog,
    Programme,
    Subject,
    Topic,
)

REQUIRED_COLUMNS = (
    "code",
    "subject",
    "topic",
    "wording",
    "domain",
    "level",
    "core",
    "methods",
    "page",
)

# Canonical CBME 2018 subject metadata: name -> (code, volume, sort_order, pdf_pages)
CBME_2018_SUBJECTS = {
    "Human Anatomy": ("AN", "Vol I", 1, "42-92"),
    "Physiology": ("PY", "Vol I", 2, "93-120"),
    "Biochemistry": ("BI", "Vol I", 3, "121-138"),
    "Pharmacology": ("PH", "Vol I", 4, "139-163"),
    "Pathology": ("PA", "Vol I", 5, "164-208"),
    "Microbiology": ("MI", "Vol I", 6, "209-232"),
    "Forensic Medicine & Toxicology": ("FM", "Vol I", 7, "233-257"),
    "Community Medicine": ("CM", "Vol II", 8, "305-324"),
    "General Medicine": ("IM", "Vol II", 9, "325-408"),
    "Respiratory Medicine": ("CT", "Vol II", 10, "409-416"),
    "Pediatrics": ("PE", "Vol II", 11, "417-469"),
    "Psychiatry": ("PS", "Vol II", 12, "470-486"),
    "Dermatology, Venereology & Leprosy": ("DR", "Vol II", 13, "487-497"),
    "Physical Medicine & Rehabilitation": ("PM", "Vol II", 14, "498-504"),
    "General Surgery": ("SU", "Vol III", 15, "552-589"),
    "Ophthalmology": ("OP", "Vol III", 16, "590-599"),
    "Otorhinolaryngology (ENT)": ("EN", "Vol III", 17, "600-613"),
    "Obstetrics & Gynaecology": ("OG", "Vol III", 18, "614-643"),
    "Orthopaedics": ("OR", "Vol III", 19, "644-659"),
    "Anaesthesiology": ("AS", "Vol III", 20, "660-669"),
    "Radiodiagnosis": ("RD", "Vol III", 21, "670-676"),
    "Radiotherapy": ("RT", "Vol III", 22, "677-680"),
    "Dentistry": ("DE", "Vol III", 23, "681-684"),
}

STD_CODE_RE = re.compile(r"^[A-Z]{2}\d+\.\d+$")
ALLOWED_DOMAINS = {"K", "S", "A", "C"}
ALLOWED_LEVELS = {"K", "KH", "S", "SH", "P"}


def normalize_code(code_raw: str) -> str:
    """Normalize source typos like 'PA 17.1', 'PA`18.2', 'PE.27.29' -> 'PA17.1', etc."""
    cleaned = code_raw.strip().replace("`", "")
    m = re.match(r"^([A-Za-z]{2})\s*\.?\s*(\d+)\s*\.\s*(\d+)$", cleaned)
    if m:
        return f"{m.group(1).upper()}{int(m.group(2))}.{int(m.group(3))}"
    return re.sub(r"\s+", "", cleaned).upper()


def extract_topic_seq(code_norm: str) -> int | None:
    """Extract numeric topic sequence from normalized code (e.g. 'AN13.4' -> 13, 'PF27.21' -> 27)."""
    m = re.match(r"^[A-Z]{2}(\d+)\.\d+$", code_norm)
    return int(m.group(1)) if m else None


def parse_methods(methods_raw: str) -> tuple[str, str]:
    """Split 'T-L: ... | Assess: ...' into (tl_methods, assessment_methods)."""
    raw = (methods_raw or "").strip()
    if not raw:
        return "", ""
    if "| Assess:" in raw:
        tl_part, assess_part = raw.split("| Assess:", 1)
        tl = re.sub(r"^T-L:\s*", "", tl_part.strip())
        assess = assess_part.strip()
        return tl, assess
    tl = re.sub(r"^T-L:\s*", "", raw)
    return tl, ""


def compute_defect_flags(
    *,
    code_raw: str,
    code_norm: str,
    subject_code: str,
    wording: str,
    domain: str,
    level: str,
    core_raw: str,
    tl_methods: str,
    assessment_methods: str,
) -> list[str]:
    flags = []
    if code_raw != code_norm:
        flags.append("malformed_code")
    if not STD_CODE_RE.match(code_norm):
        flags.append("nonstandard_code")
    m_pref = re.match(r"^([A-Z]{2})\d", code_norm)
    if m_pref and m_pref.group(1) != subject_code:
        flags.append(f"prefix_mismatch:{m_pref.group(1)}!={subject_code}")
    if "UNCLEAR" in wording or "truncated in source" in wording.lower():
        flags.append("truncated_in_source")
    if not core_raw:
        flags.append("blank_core")
    elif core_raw not in ("Y", "N"):
        flags.append(f"nonstandard_core:{core_raw}")
    dom_tokens = {t.strip() for t in re.split(r"[/,\s]+|and", domain, flags=re.I) if t.strip()}
    if not domain:
        flags.append("blank_domain")
    elif not (dom_tokens <= ALLOWED_DOMAINS):
        flags.append(f"nonstandard_domain:{domain}")
    lvl_tokens = {t.strip() for t in re.split(r"[/,\s]+", level) if t.strip()}
    if not level:
        flags.append("blank_level")
    elif not (lvl_tokens <= ALLOWED_LEVELS) or level.endswith("/"):
        flags.append(f"nonstandard_level:{level}")
    if not tl_methods:
        flags.append("blank_tl_methods")
    if not assessment_methods:
        flags.append("blank_assessment_methods")
    return flags


def derive_subject_code(name: str, used_codes: set[str]) -> str:
    letters = re.sub(r"[^A-Za-z]", "", name).upper()
    cand = (letters[:2] or "SU")
    suffix = 1
    while cand in used_codes:
        suffix += 1
        cand = f"{letters[:2] or 'S'}{suffix}"[:16]
    return cand


class Command(BaseCommand):
    help = "Import MBBS core competencies from competencies.csv idempotently."

    def add_arguments(self, parser):
        parser.add_argument("csv_path", help="Path to competencies.csv")
        parser.add_argument("--programme", default="mbbs", help="Programme slug (default: mbbs)")
        parser.add_argument(
            "--edition",
            default="cbme-2018",
            help="CurriculumEdition slug (immutable once created; default: cbme-2018)",
        )
        parser.add_argument("--year", type=int, default=2018, help="Edition year (default: 2018)")
        parser.add_argument(
            "--title",
            default="Competency Based Undergraduate Curriculum for the Indian Medical Graduate (2018)",
            help="CurriculumEdition title",
        )
        parser.add_argument(
            "--issuing-body",
            default="Medical Council of India (Board of Governors)",
            help="Issuing body name",
        )
        parser.add_argument(
            "--source-revision",
            default="",
            help="Optional revision label stored in CurriculumImportLog",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Validate and report counts without committing any database writes or import logs.",
        )

    def handle(self, *args, **options):
        csv_path = Path(options["csv_path"]).expanduser()
        if not csv_path.is_file():
            raise CommandError(f"CSV file not found: {csv_path}")

        raw_bytes = csv_path.read_bytes()
        checksum = hashlib.sha256(raw_bytes).hexdigest()

        try:
            text = raw_bytes.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise CommandError(f"CSV file must be UTF-8 encoded: {exc}") from exc

        reader = csv.DictReader(text.splitlines())
        if not reader.fieldnames:
            raise CommandError("CSV file is empty or missing a header row.")
        missing_cols = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing_cols:
            raise CommandError(f"CSV is missing required column(s): {', '.join(missing_cols)}")

        rows = list(reader)
        if not rows:
            raise CommandError("CSV file contains zero data rows.")

        dry_run = options["dry_run"]
        programme_slug = options["programme"].strip()
        edition_slug = options["edition"].strip()

        created_count = 0
        updated_count = 0
        skipped_count = 0
        duplicate_count = 0
        unresolved_count = 0
        warnings: list[str] = []
        duplicates: list[dict] = []
        defect_counter: Counter = Counter()
        subjects_seen = 0
        topics_seen = 0

        with transaction.atomic():
            programme, _ = Programme.objects.get_or_create(
                slug=programme_slug,
                defaults={
                    "name": "MBBS" if programme_slug == "mbbs" else programme_slug.upper(),
                    "short_name": "MBBS" if programme_slug == "mbbs" else programme_slug.upper()[:40],
                    "description": "Bachelor of Medicine and Bachelor of Surgery",
                },
            )
            has_default = CurriculumEdition.objects.filter(
                programme=programme, is_default=True
            ).exists()
            edition, _ = CurriculumEdition.objects.get_or_create(
                slug=edition_slug,
                defaults={
                    "programme": programme,
                    "title": options["title"],
                    "year": options["year"],
                    "issuing_body": options["issuing_body"],
                    "has_policy_hours": False,
                    "source_notes": (
                        "Imported from verified competencies.csv. Source PDF (Volumes I-III, "
                        "690 pages) does not include GMR 2018 policy hours, clinical postings, "
                        "marks, or pass criteria."
                    ),
                    "is_default": not has_default,
                },
            )
            if edition.programme_id != programme.pk:
                raise CommandError(
                    f"Edition '{edition_slug}' belongs to programme '{edition.programme.slug}', "
                    f"not '{programme_slug}'."
                )

            existing_subjects = {
                s.name: s for s in Subject.objects.filter(edition=edition)
            }
            used_subject_codes = {s.code for s in existing_subjects.values()}
            next_sort_order = max(
                (s.sort_order for s in existing_subjects.values()),
                default=len(CBME_2018_SUBJECTS),
            )

            existing_topics: dict[tuple[int, int], Topic] = {}
            next_topic_seq: dict[int, int] = {}
            for t in Topic.objects.filter(subject__edition=edition):
                existing_topics[(t.subject_id, t.seq)] = t
                next_topic_seq[t.subject_id] = max(
                    next_topic_seq.get(t.subject_id, 0), t.seq
                )

            existing_comps = {
                c.code: c for c in Competency.objects.filter(edition=edition)
            }
            seen_in_file: set[str] = set()

            for row_num, row in enumerate(rows, start=2):
                code_raw = (row.get("code") or "").strip()
                subject_name = (row.get("subject") or "").strip()
                topic_title = (row.get("topic") or "").strip()
                wording = (row.get("wording") or "").strip()
                domain = (row.get("domain") or "").strip()
                level = (row.get("level") or "").strip()
                core_raw = (row.get("core") or "").strip()
                methods_raw = row.get("methods") or ""
                page_raw = (row.get("page") or "").strip()

                if not code_raw or not subject_name or not wording:
                    unresolved_count += 1
                    warnings.append(
                        f"Row {row_num}: skipped missing required field(s) "
                        f"(code={code_raw!r}, subject={subject_name!r}, wording_empty={not wording})."
                    )
                    continue

                code_norm = normalize_code(code_raw)
                if code_norm in seen_in_file:
                    duplicate_count += 1
                    duplicates.append(
                        {"row": row_num, "code": code_norm, "code_raw": code_raw, "page": page_raw}
                    )
                    continue
                seen_in_file.add(code_norm)

                # Resolve or create Subject
                subject = existing_subjects.get(subject_name)
                if subject is None:
                    meta = CBME_2018_SUBJECTS.get(subject_name)
                    if meta:
                        s_code, s_vol, s_order, s_pages = meta
                    else:
                        next_sort_order += 1
                        s_code = derive_subject_code(subject_name, used_subject_codes)
                        s_vol, s_order, s_pages = "", next_sort_order, ""
                        warnings.append(
                            f"Row {row_num}: non-canonical subject '{subject_name}' assigned code '{s_code}'."
                        )
                    subject = Subject.objects.filter(edition=edition, code=s_code).first()
                    if subject is None:
                        subject = Subject(
                            edition=edition,
                            code=s_code,
                            name=subject_name,
                            volume=s_vol,
                            sort_order=s_order,
                            source_pages=s_pages,
                        )
                        subject.save()
                        subjects_seen += 1
                    existing_subjects[subject_name] = subject
                    used_subject_codes.add(subject.code)

                # Resolve or create Topic keyed by (subject, source topic seq) so identically
                # titled topics like AN13/AN20, AN52/AN64, and PS4/PS5 stay distinct (412/412).
                topic_key_title = topic_title or "General"
                pdf_page = int(page_raw) if page_raw.isdigit() else None
                parsed_seq = extract_topic_seq(code_norm)
                if parsed_seq is not None:
                    seq = parsed_seq
                else:
                    seq = next_topic_seq.get(subject.pk, 0) + 1
                next_topic_seq[subject.pk] = max(next_topic_seq.get(subject.pk, 0), seq)
                topic_key = (subject.pk, seq)
                topic = existing_topics.get(topic_key)
                if topic is None:
                    topic = Topic(
                        subject=subject,
                        seq=seq,
                        title=topic_key_title[:240],
                        title_raw=topic_title,
                        source_pdf_page=pdf_page,
                    )
                    topic.save()
                    existing_topics[topic_key] = topic
                    topics_seen += 1

                tl_methods, assessment_methods = parse_methods(methods_raw)
                core_status = core_raw.upper() if core_raw else ""
                defect_flags = compute_defect_flags(
                    code_raw=code_raw,
                    code_norm=code_norm,
                    subject_code=subject.code,
                    wording=wording,
                    domain=domain,
                    level=level,
                    core_raw=core_raw,
                    tl_methods=tl_methods,
                    assessment_methods=assessment_methods,
                )
                for flag in defect_flags:
                    defect_counter[flag] += 1

                existing = existing_comps.get(code_norm)
                if existing is None:
                    comp = Competency(
                        edition=edition,
                        subject=subject,
                        topic=topic,
                        code=code_norm,
                        code_raw=code_raw,
                        wording=wording,
                        source_wording=wording,
                        domain=domain,
                        level=level,
                        core_status=core_status,
                        core_raw=core_raw,
                        tl_methods=tl_methods,
                        assessment_methods=assessment_methods,
                        defect_flags=defect_flags,
                        source_pdf_page=pdf_page,
                    )
                    comp.save()
                    existing_comps[code_norm] = comp
                    created_count += 1
                else:
                    # Never overwrite immutable source_wording on re-run.
                    if existing.source_wording != wording:
                        warnings.append(
                            f"Row {row_num} ({code_norm}): incoming wording differs from immutable "
                            "source_wording; updated display 'wording' only."
                        )
                    updates = {
                        "subject_id": subject.pk,
                        "topic_id": topic.pk,
                        "code_raw": code_raw,
                        "wording": wording,
                        "domain": domain,
                        "level": level,
                        "core_status": core_status,
                        "core_raw": core_raw,
                        "tl_methods": tl_methods,
                        "assessment_methods": assessment_methods,
                        "defect_flags": defect_flags,
                        "source_pdf_page": pdf_page,
                    }
                    changed_fields = []
                    for field, new_val in updates.items():
                        if getattr(existing, field) != new_val:
                            setattr(existing, field, new_val)
                            changed_fields.append(field)
                    if changed_fields:
                        existing.save(update_fields=changed_fields)
                        updated_count += 1
                    else:
                        skipped_count += 1

            status = (
                CurriculumImportLog.STATUS_PARTIAL
                if (duplicate_count or unresolved_count)
                else CurriculumImportLog.STATUS_COMPLETED
            )
            summary = {
                "csv_filename": csv_path.name,
                "edition_slug": edition.slug,
                "dry_run": dry_run,
                "subjects_created": subjects_seen,
                "topics_created": topics_seen,
                "created": created_count,
                "updated": updated_count,
                "skipped": skipped_count,
                "duplicates": duplicate_count,
                "unresolved": unresolved_count,
                "warnings": len(warnings),
                "defect_flags_summary": dict(defect_counter.most_common()),
            }

            if dry_run:
                transaction.set_rollback(True)
                self.stdout.write(
                    f"[DRY RUN] No changes written (0 import log rows). "
                    f"edition={edition_slug} checksum={checksum[:12]}... "
                    f"subjects_new={subjects_seen} topics_new={topics_seen} "
                    f"create={created_count} update={updated_count} skip={skipped_count} "
                    f"duplicates={duplicate_count} unresolved={unresolved_count} "
                    f"warnings={len(warnings)}"
                )
                return

            edition.checksum_sha256 = checksum
            edition.imported_at = timezone.now()
            edition.save(update_fields=["checksum_sha256", "imported_at"])

            CurriculumImportLog.objects.create(
                edition=edition,
                source_revision=options["source_revision"],
                checksum_sha256=checksum,
                status=status,
                dry_run=False,
                created_count=created_count,
                updated_count=updated_count,
                skipped_count=skipped_count,
                duplicate_count=duplicate_count,
                unresolved_count=unresolved_count,
                warning_count=len(warnings),
                error_count=0,
                report_json={
                    **summary,
                    "duplicate_entries": duplicates,
                    "warning_messages": warnings[:200],
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported {edition_slug} ({status}): "
                f"subjects_new={subjects_seen} topics_new={topics_seen} "
                f"created={created_count} updated={updated_count} skipped={skipped_count} "
                f"duplicates={duplicate_count} unresolved={unresolved_count} "
                f"warnings={len(warnings)} checksum={checksum[:12]}..."
            )
        )
