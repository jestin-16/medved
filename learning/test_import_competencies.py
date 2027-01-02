"""Tests for the validation-first import_competencies management command.

All fixtures below are purely synthetic temporary CSV rows created at test
runtime; no curriculum extracts are checked into Git or test fixtures.
"""

import csv
import tempfile
from io import StringIO
from pathlib import Path

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

from .models import (
    Competency,
    CurriculumEdition,
    CurriculumImportLog,
    Programme,
    Subject,
    Topic,
)


HEADER = [
    "code",
    "subject",
    "topic",
    "wording",
    "domain",
    "level",
    "core",
    "methods",
    "page",
]


def write_csv(rows, header=HEADER):
    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8", newline=""
    )
    w = csv.writer(tmp)
    w.writerow(header)
    w.writerows(rows)
    tmp.close()
    return Path(tmp.name)


class ImportCompetenciesCommandTests(TestCase):
    SYNTHETIC_EDITION = "synthetic-mbbs-test"

    def tearDown(self):
        for p in getattr(self, "_tmp_files", []):
            p.unlink(missing_ok=True)

    def _csv(self, rows, header=HEADER):
        p = write_csv(rows, header=header)
        self._tmp_files = getattr(self, "_tmp_files", [])
        self._tmp_files.append(p)
        return str(p)

    def _sample_rows(self):
        return [
            [
                "AN1.1",
                "Human Anatomy",
                "Synthetic topic A",
                "Synthetic anatomy learning objective one",
                "K/S",
                "SH",
                "Y",
                "T-L: Lecture, DOAP session | Assess: Written/ Viva voce/skills assessment",
                "10",
            ],
            [
                "PF27.21",
                "Pediatrics",
                "Synthetic topic B",
                "Synthetic prefix mismatch row",
                "K",
                "KH",
                "y",
                "T-L: Lecture | Assess: Written",
                "20",
            ],
            [
                "PA`18.2",
                "Pathology",
                "Synthetic topic C",
                "Synthetic malformed code row",
                "K",
                "KH",
                "N",
                "T-L: Lecture | Assess: ",
                "30",
            ],
            [
                "EN4.52",
                "Otorhinolaryngology (ENT)",
                "Synthetic topic D",
                "Synthetic level typo row",
                "K",
                "ENT",
                "",
                "T-L: Lecture | Assess: Written",
                "40",
            ],
            [
                "PS5.2",
                "Psychiatry",
                "Synthetic topic E",
                "Synthetic incomplete item [UNCLEAR: truncated in source]",
                "S",
                "SH",
                "Y",
                "T-L: Bedside clinic | Assess: Skill assessment",
                "50",
            ],
        ]

    def test_default_mode_is_validate_only_and_writes_zero_rows(self):
        path = self._csv(self._sample_rows())
        out = StringIO()
        call_command("import_competencies", path, stdout=out)

        self.assertIn("[VALIDATE ONLY]", out.getvalue())
        self.assertIn("create=5", out.getvalue())
        self.assertEqual(Programme.objects.count(), 0)
        self.assertEqual(CurriculumEdition.objects.count(), 0)
        self.assertEqual(Subject.objects.count(), 0)
        self.assertEqual(Topic.objects.count(), 0)
        self.assertEqual(Competency.objects.count(), 0)
        self.assertEqual(CurriculumImportLog.objects.count(), 0)

    def test_real_edition_write_is_disabled(self):
        path = self._csv(self._sample_rows()[:1])
        with self.assertRaises(CommandError):
            call_command(
                "import_competencies",
                path,
                "--apply-synthetic",
                "--edition",
                "cbme-2018",
                stdout=StringIO(),
            )
        self.assertEqual(Competency.objects.count(), 0)
        self.assertEqual(CurriculumImportLog.objects.count(), 0)

    def test_synthetic_import_populates_flags_neutral_provenance_and_is_idempotent(self):
        path = self._csv(self._sample_rows())
        out1 = StringIO()
        call_command(
            "import_competencies",
            path,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            "--use-cbme-2018-map",
            stdout=out1,
        )

        self.assertEqual(Programme.objects.count(), 1)
        ed = CurriculumEdition.objects.get(slug=self.SYNTHETIC_EDITION)
        self.assertFalse(ed.has_policy_hours)
        self.assertFalse(ed.is_default)
        self.assertNotIn("verified", ed.source_notes.lower().replace("not verified", ""))
        self.assertEqual(len(ed.checksum_sha256), 64)
        self.assertIsNotNone(ed.imported_at)
        self.assertEqual(Subject.objects.count(), 5)
        self.assertEqual(Topic.objects.count(), 5)
        self.assertEqual(Competency.objects.count(), 5)

        an11 = Competency.objects.get(edition=ed, code="AN1.1")
        self.assertEqual(an11.tl_methods, "Lecture, DOAP session")
        self.assertEqual(an11.assessment_methods, "Written/ Viva voce/skills assessment")
        self.assertEqual(an11.source_pdf_page, 10)
        self.assertEqual(an11.defect_flags, [])

        # PF27.21 stays owned by Pediatrics (PE)
        pf = Competency.objects.get(edition=ed, code="PF27.21")
        self.assertEqual(pf.subject.code, "PE")
        self.assertIn("prefix_mismatch:PF!=PE", pf.defect_flags)
        self.assertIn("nonstandard_core:y", pf.defect_flags)
        self.assertEqual(pf.core_raw, "y")

        # Malformed code normalized while keeping code_raw
        pa = Competency.objects.get(edition=ed, code="PA18.2")
        self.assertEqual(pa.code_raw, "PA`18.2")
        self.assertIn("malformed_code", pa.defect_flags)
        self.assertIn("blank_assessment_methods", pa.defect_flags)

        # Level typo and blank core preserved
        en = Competency.objects.get(edition=ed, code="EN4.52")
        self.assertIn("nonstandard_level:ENT", en.defect_flags)
        self.assertIn("blank_core", en.defect_flags)

        # Truncated wording flagged
        ps = Competency.objects.get(edition=ed, code="PS5.2")
        self.assertIn("truncated_in_source", ps.defect_flags)

        log1 = CurriculumImportLog.objects.get()
        self.assertEqual(log1.status, CurriculumImportLog.STATUS_COMPLETED)
        self.assertEqual(log1.created_count, 5)
        self.assertEqual(log1.updated_count, 0)
        self.assertEqual(log1.skipped_count, 0)

        # Re-run must be idempotent
        call_command(
            "import_competencies",
            path,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            "--use-cbme-2018-map",
            stdout=StringIO(),
        )
        self.assertEqual(Competency.objects.count(), 5)
        self.assertEqual(CurriculumImportLog.objects.count(), 2)
        log2 = CurriculumImportLog.objects.order_by("-pk").first()
        self.assertEqual(log2.created_count, 0)
        self.assertEqual(log2.updated_count, 0)
        self.assertEqual(log2.skipped_count, 5)

    def test_rerun_preserves_existing_records_and_faculty_edits(self):
        rows = self._sample_rows()[:1]
        p1 = self._csv(rows)
        call_command(
            "import_competencies",
            p1,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )

        comp = Competency.objects.get(edition__slug=self.SYNTHETIC_EDITION, code="AN1.1")
        comp.wording = "Faculty-reviewed synthetic wording"
        comp.level = "S"
        comp.save(update_fields=["wording", "level"])

        changed = [list(rows[0])]
        changed[0][3] = "Changed CSV synthetic wording"
        changed[0][5] = "KH"
        p2 = self._csv(changed)

        # Default re-run skips existing records completely
        call_command(
            "import_competencies",
            p2,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )
        comp.refresh_from_db()
        self.assertEqual(comp.wording, "Faculty-reviewed synthetic wording")
        self.assertEqual(comp.level, "S")
        self.assertEqual(comp.source_wording, "Synthetic anatomy learning objective one")
        log_skip = CurriculumImportLog.objects.order_by("-pk").first()
        self.assertEqual(log_skip.updated_count, 0)
        self.assertEqual(log_skip.skipped_count, 1)
        self.assertGreaterEqual(log_skip.warning_count, 1)

        # Explicit --update-existing updates non-wording fields while preserving faculty wording & source_wording
        call_command(
            "import_competencies",
            p2,
            "--apply-synthetic",
            "--update-existing",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )
        comp.refresh_from_db()
        self.assertEqual(comp.wording, "Faculty-reviewed synthetic wording")
        self.assertEqual(comp.level, "KH")
        self.assertEqual(comp.source_wording, "Synthetic anatomy learning objective one")
        log_upd = CurriculumImportLog.objects.order_by("-pk").first()
        self.assertEqual(log_upd.updated_count, 1)

    def test_duplicates_and_unresolved_abort_atomically_unless_allow_partial(self):
        rows = [
            self._sample_rows()[0],
            ["AN 1.1", "Human Anatomy", "Synthetic topic A", "Dup row", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "10"],
            ["", "Human Anatomy", "Synthetic topic A", "Missing code", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "10"],
        ]
        path = self._csv(rows)

        with self.assertRaises(CommandError):
            call_command(
                "import_competencies",
                path,
                "--apply-synthetic",
                "--edition",
                self.SYNTHETIC_EDITION,
                stdout=StringIO(),
            )
        self.assertEqual(Competency.objects.count(), 0)
        self.assertEqual(CurriculumImportLog.objects.count(), 0)

        call_command(
            "import_competencies",
            path,
            "--apply-synthetic",
            "--allow-partial",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )
        self.assertEqual(Competency.objects.count(), 1)
        log = CurriculumImportLog.objects.get()
        self.assertEqual(log.status, CurriculumImportLog.STATUS_PARTIAL)
        self.assertEqual(log.created_count, 1)
        self.assertEqual(log.duplicate_count, 1)
        self.assertEqual(log.unresolved_count, 1)

    def test_non_2018_edition_does_not_receive_cbme_2018_page_metadata(self):
        path = self._csv(self._sample_rows()[:1])
        call_command(
            "import_competencies",
            path,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )
        subj = Subject.objects.get(edition__slug=self.SYNTHETIC_EDITION)
        self.assertEqual(subj.volume, "")
        self.assertEqual(subj.source_pages, "")

    def test_invalid_file_headers_and_mismatched_programme_raise_command_error(self):
        with self.assertRaises(CommandError):
            call_command("import_competencies", "does-not-exist.csv", stdout=StringIO())

        missing = self._csv([], header=["code", "subject"])
        with self.assertRaises(CommandError):
            call_command("import_competencies", missing, stdout=StringIO())

        dup_header = self._csv([], header=HEADER + ["code"])
        with self.assertRaises(CommandError):
            call_command("import_competencies", dup_header, stdout=StringIO())

        path = self._csv(self._sample_rows()[:1])
        call_command(
            "import_competencies",
            path,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )
        with self.assertRaises(CommandError):
            call_command(
                "import_competencies",
                path,
                "--apply-synthetic",
                "--edition",
                self.SYNTHETIC_EDITION,
                "--programme",
                "nursing",
                stdout=StringIO(),
            )

    def test_same_topic_title_with_different_seq_creates_distinct_topics(self):
        rows = [
            ["AN13.1", "Human Anatomy", "Repeated synthetic heading", "Item A", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "50"],
            ["AN20.1", "Human Anatomy", "Repeated synthetic heading", "Item B", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "55"],
        ]
        path = self._csv(rows)
        call_command(
            "import_competencies",
            path,
            "--apply-synthetic",
            "--edition",
            self.SYNTHETIC_EDITION,
            stdout=StringIO(),
        )
        seqs = list(Topic.objects.order_by("seq").values_list("seq", flat=True))
        self.assertEqual(seqs, [13, 20])
