"""Validation, versioning, timer, and review services for OSCE/OSPE practical stations (MBBS-044)."""

import math
from datetime import timedelta

from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.db import IntegrityError, transaction
from django.db.models import Case, Count, IntegerField, Max, Q, Value, When
from django.db.models.functions import Coalesce
from django.utils import timezone

from ..models import (
    PracticalStation,
    PracticalStationVersion,
    StationAttempt,
    StationFacultyReview,
)
from ..roles import is_faculty_user
from .assessments import validate_question_image

MAX_SECTIONS = 10
MAX_CHECKLIST_ITEMS = 30


class StationConflictError(ValidationError):
    """Raised when an edit, publish, or close uses missing, invalid, or stale edit state."""

    def __init__(
        self,
        message,
        *,
        reason="conflict",
        current_station=None,
        current_version=None,
    ):
        super().__init__(message)
        self.reason = reason
        self.current_station = current_station
        self.current_version = current_version


def make_station_edit_token(station, version):
    """Return an edit-state token binding both the latest version PK and station edit revision."""
    return f"{version.pk}:{station.edit_revision}"


def parse_station_edit_token(raw_token):
    """Parse '<version_pk>:<edit_revision>' into a pair of positive integers, or None."""
    raw = str(raw_token or "").strip()
    if not raw or ":" not in raw:
        return None
    parts = raw.split(":")
    if len(parts) != 2:
        return None
    try:
        ver_pk = int(parts[0])
        edit_rev = int(parts[1])
    except (TypeError, ValueError):
        return None
    if ver_pk <= 0 or edit_rev <= 0:
        return None
    return ver_pk, edit_rev


def format_duration_mmss(total_seconds):
    """Format a non-negative number of seconds as M:SS."""
    secs = max(0, int(total_seconds))
    return f"{secs // 60}:{secs % 60:02d}"


def _verify_locked_edit_state(locked_station, latest, expected_token):
    """Verify expected_token against locked station and latest version rows."""
    parsed = parse_station_edit_token(expected_token)
    if parsed is None:
        raise StationConflictError(
            "Missing or invalid station edit state. Reload the latest version before saving, publishing, or closing.",
            reason="missing_token",
            current_station=locked_station,
            current_version=latest,
        )
    expected_ver_pk, expected_rev = parsed
    if (
        latest is None
        or expected_ver_pk != latest.pk
        or expected_rev != locked_station.edit_revision
    ):
        raise StationConflictError(
            "This station changed in another tab or session. Your unsaved input has been kept below; reload and review the latest version before applying changes.",
            reason="conflict",
            current_station=locked_station,
            current_version=latest,
        )


def parse_sections_text(raw_text):
    """Parse ordered sections: one per line as 'Title | Optional instructions'."""
    lines = [line.strip() for line in (raw_text or "").splitlines() if line.strip()]
    if not (1 <= len(lines) <= MAX_SECTIONS):
        raise ValidationError(f"Enter 1 to {MAX_SECTIONS} ordered sections (one per line).")
    sections = []
    seen_titles = set()
    for idx, line in enumerate(lines, start=1):
        parts = [p.strip() for p in line.split("|", 1)]
        title = parts[0]
        prompt = parts[1] if len(parts) > 1 else ""
        if not title:
            raise ValidationError(f"Section {idx} must include a title.")
        if len(title) > 120:
            raise ValidationError(f"Section {idx} title must be 120 characters or fewer.")
        if len(prompt) > 600:
            raise ValidationError(f"Section {idx} instructions must be 600 characters or fewer.")
        key = title.casefold()
        if key in seen_titles:
            raise ValidationError(f"Section title '{title}' is duplicated.")
        seen_titles.add(key)
        sections.append({"id": f"sec-{idx}", "order": idx, "title": title, "prompt": prompt})
    return sections


def parse_checklist_text(raw_text, sections):
    """Parse ordered checklist items.

    Accepted formats per line:
      - 'Item text' (assigned to section 1)
      - 'SectionNumber | Item text'
      - 'SectionNumber | Item text | Optional guidance'
    """
    lines = [line.strip() for line in (raw_text or "").splitlines() if line.strip()]
    if not (1 <= len(lines) <= MAX_CHECKLIST_ITEMS):
        raise ValidationError(
            f"Enter 1 to {MAX_CHECKLIST_ITEMS} checklist items (one per line)."
        )
    valid_sec_nums = {s["order"]: s["id"] for s in sections}
    items = []
    seen_texts = set()
    for idx, line in enumerate(lines, start=1):
        parts = [p.strip() for p in line.split("|", 2)]
        if len(parts) == 1:
            sec_num = 1
            text = parts[0]
            guidance = ""
        else:
            try:
                sec_num = int(parts[0])
            except ValueError:
                raise ValidationError(
                    f"Checklist line {idx}: start with a valid section number (1–{len(sections)}) before '|'."
                )
            if sec_num not in valid_sec_nums:
                raise ValidationError(
                    f"Checklist line {idx}: section {sec_num} does not exist (use 1–{len(sections)})."
                )
            text = parts[1]
            guidance = parts[2] if len(parts) > 2 else ""
        if not text:
            raise ValidationError(f"Checklist line {idx} must include item text.")
        if len(text) > 220:
            raise ValidationError(f"Checklist line {idx} text must be 220 characters or fewer.")
        if len(guidance) > 300:
            raise ValidationError(f"Checklist line {idx} guidance must be 300 characters or fewer.")
        key = text.casefold()
        if key in seen_texts:
            raise ValidationError(f"Checklist item '{text}' is duplicated.")
        seen_texts.add(key)
        items.append(
            {
                "id": f"item-{idx}",
                "order": idx,
                "section_id": valid_sec_nums[sec_num],
                "section_order": sec_num,
                "text": text,
                "guidance": guidance,
            }
        )
    return items


def sections_to_text(sections):
    lines = []
    for sec in sections or []:
        title = sec.get("title", "")
        prompt = sec.get("prompt", "")
        lines.append(f"{title} | {prompt}" if prompt else title)
    return "\n".join(lines)


def checklist_to_text(items):
    lines = []
    for item in items or []:
        sec_order = item.get("section_order", 1)
        text = item.get("text", "")
        guidance = item.get("guidance", "")
        if guidance:
            lines.append(f"{sec_order} | {text} | {guidance}")
        else:
            lines.append(f"{sec_order} | {text}")
    return "\n".join(lines)


def group_checklist_by_section(version):
    """Return ordered list of {'section': ..., 'items': [...]} for templates."""
    by_sec = {}
    for item in version.checklist_items or []:
        by_sec.setdefault(item.get("section_id"), []).append(item)
    return [
        {"section": sec, "items": by_sec.get(sec.get("id"), [])}
        for sec in (version.sections or [])
    ]


def _cleanup_new_storage_file(storage, saved_name, existing_name=""):
    """Best-effort removal of a file created during a failed operation only."""
    if not storage or not saved_name or saved_name == existing_name:
        return
    try:
        storage.delete(saved_name)
    except OSError:
        pass


def _copy_diagram_bytes(
    version,
    source_field,
    *,
    field_name,
    missing_msg,
    invalid_msg,
    storage_msg,
    alt_override="",
    source_question=None,
):
    """Validate and copy diagram bytes into version.diagram_image without leaking paths.

    Returns (storage, saved_name) for cleanup if the enclosing DB operation fails.
    """
    if not source_field:
        return None
    try:
        with source_field.open("rb") as fh:
            data = fh.read()
    except OSError:
        raise ValidationError({field_name: missing_msg})
    if not data:
        raise ValidationError({field_name: invalid_msg})
    name = (source_field.name or "diagram.png").rsplit("/", 1)[-1]
    content_file = ContentFile(data, name=name)
    try:
        validate_question_image(content_file)
    except (ValidationError, ValueError, OSError):
        raise ValidationError({field_name: invalid_msg})
    content_file.seek(0)
    try:
        version.diagram_image.save(name, content_file, save=False)
    except OSError:
        raise ValidationError({field_name: storage_msg})
    version.diagram_alt = (alt_override or "").strip()[:240]
    version.source_question = source_question
    return (version.diagram_image.storage, version.diagram_image.name)


def copy_diagram_from_question(version, source_question, alt_override=""):
    """Copy validated bytes from an authorised same-course Question image into the version."""
    if not source_question or not source_question.image:
        return None
    return _copy_diagram_bytes(
        version,
        source_question.image,
        field_name="diagram_question",
        missing_msg=(
            "The selected diagram image is currently unavailable or unreadable. "
            "Choose another diagram or select 'None (text-only station)'."
        ),
        invalid_msg=(
            "The selected diagram file is not a valid supported PNG, JPEG, or WebP image "
            "(16–4096 px, up to 5 MiB). Choose another diagram or select 'None (text-only station)'."
        ),
        storage_msg=(
            "The diagram could not be saved right now. Please try again or select "
            "'None (text-only station)'."
        ),
        alt_override=alt_override or source_question.image_alt or "",
        source_question=source_question,
    )


def copy_diagram_from_version(new_version, previous_version, alt_override=""):
    """Preserve an existing version's immutable diagram bytes on a new station version."""
    if not previous_version or not previous_version.diagram_image:
        return None
    resolved_alt = (alt_override or previous_version.diagram_alt or "").strip()
    if not resolved_alt:
        raise ValidationError(
            {
                "diagram_alt": (
                    "Provide accessible description text for the diagram, or uncheck "
                    "'Keep current diagram' to save a text-only version."
                )
            }
        )
    return _copy_diagram_bytes(
        new_version,
        previous_version.diagram_image,
        field_name="keep_existing_diagram",
        missing_msg=(
            "The previous version's diagram file is currently unavailable or unreadable. "
            "Choose a replacement course diagram or uncheck 'Keep current diagram' to save a text-only version."
        ),
        invalid_msg=(
            "The previous version's diagram file is invalid or unreadable. "
            "Choose a replacement course diagram or uncheck 'Keep current diagram' to save a text-only version."
        ),
        storage_msg=(
            "The existing diagram could not be copied to the new version right now. "
            "Please try again or choose a replacement diagram."
        ),
        alt_override=resolved_alt,
        source_question=previous_version.source_question,
    )


def validate_version_diagram(version, *, alt_override=None, field_name="keep_existing_diagram"):
    """Validate a station version's own stored diagram file and accessible description.

    Does not depend on source_question remaining present or readable, and never exposes
    filesystem paths in error messages. Text-only stations pass cleanly.
    """
    if not version or not version.diagram_image:
        return
    alt_text = (version.diagram_alt if alt_override is None else alt_override) or ""
    if not alt_text.strip():
        raise ValidationError(
            {
                "diagram_alt": (
                    "Provide accessible description text for the diagram before publishing, "
                    "or uncheck 'Keep current diagram' and save to switch to a text-only station."
                )
            }
        )
    try:
        with version.diagram_image.open("rb") as fh:
            data = fh.read()
    except OSError:
        raise ValidationError(
            {
                field_name: (
                    "This version's diagram file is currently unavailable or unreadable. "
                    "Choose a replacement course diagram, or uncheck 'Keep current diagram' "
                    "and save to switch to a text-only station."
                )
            }
        )
    if not data:
        raise ValidationError(
            {
                field_name: (
                    "This version's diagram file is not a valid supported PNG, JPEG, or WebP image "
                    "(16–4096 px, up to 5 MiB). Choose a replacement course diagram, or uncheck "
                    "'Keep current diagram' and save to switch to a text-only station."
                )
            }
        )
    name = (version.diagram_image.name or "diagram.png").rsplit("/", 1)[-1]
    content_file = ContentFile(data, name=name)
    try:
        validate_question_image(content_file)
    except (ValidationError, ValueError, OSError):
        raise ValidationError(
            {
                field_name: (
                    "This version's diagram file is not a valid supported PNG, JPEG, or WebP image "
                    "(16–4096 px, up to 5 MiB). Choose a replacement course diagram, or uncheck "
                    "'Keep current diagram' and save to switch to a text-only station."
                )
            }
        )


def get_version_diagram_error(version):
    """Read-only check returning a safe user-facing error message if a diagram is unusable."""
    if not version or not version.diagram_image:
        return ""
    try:
        validate_version_diagram(version)
    except ValidationError as exc:
        return exc.messages[0]
    return ""


def _validate_diagram_question_choice(course_id, diagram_question, diagram_alt):
    if diagram_question is None:
        return
    if diagram_question.lesson.course_id != course_id:
        raise ValidationError(
            {"diagram_question": "Selected diagram must belong to the same course."}
        )
    if not diagram_question.image:
        raise ValidationError(
            {"diagram_question": "Selected question does not have an attached diagram."}
        )
    if not (diagram_alt or diagram_question.image_alt or "").strip():
        raise ValidationError(
            {"diagram_alt": "Provide accessible alt text for the diagram."}
        )


def _validate_source_diagram_before_create(diagram_question):
    """Read and validate source diagram bytes before inserting any station rows."""
    if not diagram_question:
        return None, ""
    if not diagram_question.image:
        raise ValidationError(
            {"diagram_question": "Selected question does not have an attached diagram."}
        )
    try:
        with diagram_question.image.open("rb") as fh:
            data = fh.read()
    except OSError:
        raise ValidationError(
            {
                "diagram_question": (
                    "The selected diagram image is currently unavailable or unreadable. "
                    "Choose another diagram or select 'None (text-only station)'."
                )
            }
        )
    if not data:
        raise ValidationError(
            {
                "diagram_question": (
                    "The selected diagram file is not a valid supported PNG, JPEG, or WebP image "
                    "(16–4096 px, up to 5 MiB). Choose another diagram or select 'None (text-only station)'."
                )
            }
        )
    name = (diagram_question.image.name or "diagram.png").rsplit("/", 1)[-1]
    content_file = ContentFile(data, name=name)
    try:
        validate_question_image(content_file)
    except (ValidationError, ValueError, OSError):
        raise ValidationError(
            {
                "diagram_question": (
                    "The selected diagram file is not a valid supported PNG, JPEG, or WebP image "
                    "(16–4096 px, up to 5 MiB). Choose another diagram or select 'None (text-only station)'."
                )
            }
        )
    return data, name


@transaction.atomic
def create_station_with_initial_version(
    lesson,
    *,
    author,
    title,
    station_type,
    instructions,
    duration_minutes,
    sections,
    checklist_items,
    debrief,
    diagram_question=None,
    diagram_alt="",
):
    """Atomically create a draft station and its initial version 1 (or leave zero rows)."""
    _validate_diagram_question_choice(lesson.course_id, diagram_question, diagram_alt)
    diagram_bytes, diagram_name = _validate_source_diagram_before_create(diagram_question)

    station = PracticalStation.objects.create(
        lesson=lesson,
        status=PracticalStation.STATUS_DRAFT,
        edit_revision=1,
    )
    ver = PracticalStationVersion(
        station=station,
        version_number=1,
        title=title.strip(),
        station_type=station_type,
        instructions=instructions.strip(),
        duration_minutes=int(duration_minutes),
        sections=sections,
        checklist_items=checklist_items,
        debrief=debrief.strip(),
        created_by=author,
    )
    newly_written = None
    try:
        if diagram_bytes is not None:
            try:
                ver.diagram_image.save(
                    diagram_name, ContentFile(diagram_bytes, name=diagram_name), save=False
                )
            except OSError:
                raise ValidationError(
                    {
                        "diagram_question": (
                            "The diagram could not be saved right now. Please try again or select "
                            "'None (text-only station)'."
                        )
                    }
                )
            newly_written = (ver.diagram_image.storage, ver.diagram_image.name)
            ver.diagram_alt = (diagram_alt or diagram_question.image_alt or "").strip()[:240]
            ver.source_question = diagram_question
        ver.save()
    except BaseException:
        if newly_written is not None:
            _cleanup_new_storage_file(newly_written[0], newly_written[1], existing_name="")
        raise
    return station, ver


@transaction.atomic
def save_station_version(
    station,
    *,
    author,
    title,
    station_type,
    instructions,
    duration_minutes,
    sections,
    checklist_items,
    debrief,
    diagram_question=None,
    diagram_alt="",
    keep_existing_diagram=False,
    previous_version=None,
    publish=False,
    expected_token=None,
    require_token=True,
):
    """Create a new immutable version (or update an unused draft version safely).

    Always locks the station and latest version row, checks expected_token, and
    increments edit_revision on every successful mutation (including in-place drafts).
    """
    locked_station = PracticalStation.objects.select_for_update().get(pk=station.pk)
    latest = (
        PracticalStationVersion.objects.select_for_update()
        .filter(station=locked_station)
        .order_by("-version_number", "-pk")
        .first()
    )
    if require_token:
        _verify_locked_edit_state(locked_station, latest, expected_token)

    _validate_diagram_question_choice(
        locked_station.lesson.course_id, diagram_question, diagram_alt
    )

    can_update_in_place = (
        latest is not None
        and locked_station.status == PracticalStation.STATUS_DRAFT
        and locked_station.published_version_id is None
        and not latest.attempts.exists()
    )
    if can_update_in_place:
        ver = latest
        old_diagram_name = ver.diagram_image.name if ver.diagram_image else ""
    else:
        max_num = (
            PracticalStationVersion.objects.filter(station=locked_station).aggregate(
                m=Max("version_number")
            )["m"]
            or 0
        )
        ver = PracticalStationVersion(
            station=locked_station,
            version_number=max_num + 1,
            created_by=author,
        )
        old_diagram_name = ""

    ver.title = title.strip()
    ver.station_type = station_type
    ver.instructions = instructions.strip()
    ver.duration_minutes = int(duration_minutes)
    ver.sections = sections
    ver.checklist_items = checklist_items
    ver.debrief = debrief.strip()

    ref_prev = previous_version or latest
    newly_written = None
    try:
        if diagram_question is not None:
            newly_written = copy_diagram_from_question(
                ver, diagram_question, alt_override=diagram_alt
            )
        elif keep_existing_diagram and ref_prev is not None and ref_prev.diagram_image:
            if not can_update_in_place or ver.pk != ref_prev.pk:
                newly_written = copy_diagram_from_version(
                    ver, ref_prev, alt_override=diagram_alt
                )
            else:
                resolved_alt = (diagram_alt or ver.diagram_alt or "").strip()[:240]
                if publish:
                    validate_version_diagram(ver, alt_override=resolved_alt)
                ver.diagram_alt = resolved_alt
        else:
            ver.diagram_image = ""
            ver.diagram_alt = ""
            ver.source_question = None

        ver.save()
        locked_station.edit_revision += 1
        update_fields = ["edit_revision", "updated"]
        if publish:
            locked_station.status = PracticalStation.STATUS_PUBLISHED
            locked_station.published_version = ver
            update_fields.extend(["status", "published_version"])
        locked_station.save(update_fields=update_fields)
    except BaseException:
        if newly_written is not None:
            _cleanup_new_storage_file(
                newly_written[0], newly_written[1], existing_name=old_diagram_name
            )
        raise
    return ver


@transaction.atomic
def publish_station_version(station, *, expected_token):
    """Publish the exact reviewed latest version atomically under lock."""
    locked_station = PracticalStation.objects.select_for_update().get(pk=station.pk)
    latest = (
        PracticalStationVersion.objects.select_for_update()
        .filter(station=locked_station)
        .order_by("-version_number", "-pk")
        .first()
    )
    _verify_locked_edit_state(locked_station, latest, expected_token)
    if not latest.sections or not latest.checklist_items:
        raise ValidationError("Cannot publish a station with an empty checklist.")
    validate_version_diagram(latest)
    locked_station.status = PracticalStation.STATUS_PUBLISHED
    locked_station.published_version = latest
    locked_station.edit_revision += 1
    locked_station.save(
        update_fields=["status", "published_version", "edit_revision", "updated"]
    )
    return locked_station, latest


@transaction.atomic
def close_station(station, *, expected_token):
    """Close a station to new attempts atomically under lock."""
    locked_station = PracticalStation.objects.select_for_update().get(pk=station.pk)
    latest = (
        PracticalStationVersion.objects.select_for_update()
        .filter(station=locked_station)
        .order_by("-version_number", "-pk")
        .first()
    )
    _verify_locked_edit_state(locked_station, latest, expected_token)
    locked_station.status = PracticalStation.STATUS_CLOSED
    locked_station.edit_revision += 1
    locked_station.save(update_fields=["status", "edit_revision", "updated"])
    return locked_station, latest


def start_or_resume_station_attempt(student, station, *, now=None):
    """Start a new run pinned to the current published version, or return the active run."""
    ref_now = now or timezone.now()
    with transaction.atomic():
        locked_station = PracticalStation.objects.select_for_update().get(pk=station.pk)
        existing = (
            StationAttempt.objects.select_for_update()
            .filter(
                student=student,
                station=locked_station,
                status=StationAttempt.STATUS_IN_PROGRESS,
            )
            .first()
        )
        if existing is not None:
            return existing, False
        if (
            locked_station.status != PracticalStation.STATUS_PUBLISHED
            or locked_station.published_version_id is None
        ):
            return None, False
        version = locked_station.published_version
        deadline = ref_now + timedelta(minutes=version.duration_minutes)
        try:
            attempt = StationAttempt.objects.create(
                station=locked_station,
                version=version,
                student=student,
                status=StationAttempt.STATUS_IN_PROGRESS,
                started_at=ref_now,
                deadline_at=deadline,
            )
            return attempt, True
        except IntegrityError:
            existing = StationAttempt.objects.filter(
                student=student,
                station=locked_station,
                status=StationAttempt.STATUS_IN_PROGRESS,
            ).first()
            return existing, False


def finish_station_attempt(attempt, *, now=None):
    """Transition an in-progress run to finished (idempotent on duplicate finish)."""
    ref_now = now or timezone.now()
    with transaction.atomic():
        locked = StationAttempt.objects.select_for_update().get(pk=attempt.pk)
        if locked.status != StationAttempt.STATUS_IN_PROGRESS:
            return locked, False
        elapsed = max(0, math.ceil((ref_now - locked.started_at).total_seconds()))
        locked.finished_at = ref_now
        locked.elapsed_seconds = elapsed
        locked.is_late = ref_now > locked.deadline_at
        locked.status = StationAttempt.STATUS_FINISHED
        locked.save(
            update_fields=["finished_at", "elapsed_seconds", "is_late", "status"]
        )
        return locked, True


def submit_self_assessment(attempt, *, ratings, self_notes="", now=None):
    """Record the learner's one-time checklist self-assessment for a finished run."""
    ref_now = now or timezone.now()
    with transaction.atomic():
        locked = (
            StationAttempt.objects.select_for_update(of=("self",))
            .select_related("version")
            .get(pk=attempt.pk)
        )
        if locked.status == StationAttempt.STATUS_IN_PROGRESS:
            return locked, "not_finished"
        if locked.status == StationAttempt.STATUS_SELF_ASSESSED:
            return locked, "already_submitted"

        rows = []
        for item in locked.version.checklist_items or []:
            iid = item["id"]
            val = ratings.get(iid)
            if val not in ("done", "missed"):
                return locked, "invalid"
            rows.append(
                {
                    "item_id": iid,
                    "section_id": item.get("section_id", ""),
                    "section_order": item.get("section_order", 1),
                    "text": item.get("text", ""),
                    "status": val,
                }
            )
        locked.self_assessment = rows
        locked.self_notes = (self_notes or "").strip()[:2000]
        locked.self_assessed_at = ref_now
        locked.status = StationAttempt.STATUS_SELF_ASSESSED
        locked.save(
            update_fields=[
                "self_assessment",
                "self_notes",
                "self_assessed_at",
                "status",
            ]
        )
        return locked, "saved"


def submit_faculty_checklist_review(attempt, *, reviewer, results, feedback):
    """Save one immutable separate faculty checklist review without altering learner ratings."""
    if attempt.student_id == reviewer.pk:
        return None, "self_review"
    clean_feedback = (feedback or "").strip()
    if not clean_feedback:
        return None, "invalid"
    with transaction.atomic():
        locked = (
            StationAttempt.objects.select_for_update(of=("self",))
            .select_related("version")
            .get(pk=attempt.pk)
        )
        if locked.status == StationAttempt.STATUS_IN_PROGRESS:
            return None, "not_finished"
        if StationFacultyReview.objects.filter(attempt=locked).exists():
            return None, "already_reviewed"

        rows = []
        for item in locked.version.checklist_items or []:
            iid = item["id"]
            entry = results.get(iid) or {}
            status = entry.get("status")
            if status not in ("met", "needs_work", "not_observed"):
                return None, "invalid"
            rows.append(
                {
                    "item_id": iid,
                    "section_id": item.get("section_id", ""),
                    "section_order": item.get("section_order", 1),
                    "text": item.get("text", ""),
                    "status": status,
                    "comment": (entry.get("comment") or "").strip()[:300],
                }
            )
        try:
            review = StationFacultyReview.objects.create(
                attempt=locked,
                student=locked.student,
                reviewer=reviewer,
                station_version=locked.version,
                checklist_results=rows,
                feedback=clean_feedback[:3000],
            )
            return review, "saved"
        except IntegrityError:
            return None, "already_reviewed"


def student_station_dashboard_qs(user, *, filter_kind="all"):
    """Access-scoped StationAttempt queryset for the student dashboard and full list.

    Prioritises active runs (including on closed stations), finished runs awaiting
    self-assessment, and recent faculty-reviewed runs. Never exposes private notes,
    debriefs, checklist rubrics, or answer keys.
    """
    if not user or not user.is_authenticated:
        return StationAttempt.objects.none()
    qs = (
        StationAttempt.objects.filter(
            student=user,
            station__lesson__published=True,
            station__lesson__course__students=user,
        )
        .exclude(station__lesson__course__instructor=user)
        .filter(
            Q(status=StationAttempt.STATUS_IN_PROGRESS)
            | Q(status=StationAttempt.STATUS_FINISHED)
            | Q(
                status=StationAttempt.STATUS_SELF_ASSESSED,
                faculty_review__isnull=False,
            )
        )
        .select_related(
            "station",
            "station__lesson",
            "station__lesson__course",
            "version",
            "faculty_review",
        )
        .only(
            "id",
            "station_id",
            "version_id",
            "student_id",
            "status",
            "started_at",
            "deadline_at",
            "finished_at",
            "elapsed_seconds",
            "is_late",
            "self_assessed_at",
            "station__id",
            "station__status",
            "station__lesson_id",
            "station__lesson__id",
            "station__lesson__title",
            "station__lesson__published",
            "station__lesson__course_id",
            "station__lesson__course__id",
            "station__lesson__course__title",
            "station__lesson__course__instructor_id",
            "version__id",
            "version__title",
            "version__version_number",
            "version__station_type",
            "version__duration_minutes",
            "faculty_review__id",
            "faculty_review__attempt_id",
            "faculty_review__reviewed_at",
        )
        .annotate(
            dash_priority=Case(
                When(status=StationAttempt.STATUS_IN_PROGRESS, then=Value(0)),
                When(status=StationAttempt.STATUS_FINISHED, then=Value(1)),
                default=Value(2),
                output_field=IntegerField(),
            ),
            activity_at=Coalesce(
                "faculty_review__reviewed_at",
                "finished_at",
                "started_at",
            ),
        )
    )
    if filter_kind == "active":
        qs = qs.filter(status=StationAttempt.STATUS_IN_PROGRESS)
    elif filter_kind == "checklist":
        qs = qs.filter(status=StationAttempt.STATUS_FINISHED)
    elif filter_kind == "feedback":
        qs = qs.filter(
            status=StationAttempt.STATUS_SELF_ASSESSED,
            faculty_review__isnull=False,
        )
    return qs.order_by("dash_priority", "-activity_at", "-pk")


def get_student_station_dashboard_summary(user, *, limit=5, now=None):
    """Return bounded summary counts and prioritised preview rows for student_dashboard."""
    ref_now = now or timezone.now()
    base_qs = student_station_dashboard_qs(user)
    counts = base_qs.aggregate(
        total=Count("pk"),
        active=Count("pk", filter=Q(status=StationAttempt.STATUS_IN_PROGRESS)),
        checklist=Count("pk", filter=Q(status=StationAttempt.STATUS_FINISHED)),
        feedback=Count(
            "pk",
            filter=Q(
                status=StationAttempt.STATUS_SELF_ASSESSED,
                faculty_review__isnull=False,
            ),
        ),
    )
    total = counts["total"] or 0
    rows = []
    if total:
        for att in base_qs[:limit]:
            rows.append(serialize_station_dashboard_row(att, ref_now))
    return {
        "total": total,
        "active_count": counts["active"] or 0,
        "checklist_count": counts["checklist"] or 0,
        "feedback_count": counts["feedback"] or 0,
        "items": rows,
        "has_more": total > len(rows),
    }


def serialize_station_dashboard_row(attempt, now):
    """Build a minimal, safe display dictionary for one station dashboard entry."""
    is_active = attempt.status == StationAttempt.STATUS_IN_PROGRESS
    is_checklist = attempt.status == StationAttempt.STATUS_FINISHED
    if is_active:
        remaining_seconds = max(0, math.ceil((attempt.deadline_at - now).total_seconds()))
        is_overdue = now > attempt.deadline_at
        timer_display = (
            "Past target time"
            if is_overdue
            else f"{format_duration_mmss(remaining_seconds)} remaining"
        )
        action_label = "Resume"
        status_label = "Active run"
        kind = "active"
    elif is_checklist:
        timer_display = ""
        is_overdue = False
        action_label = "Complete checklist"
        status_label = "Awaiting self-assessment"
        kind = "checklist"
    else:
        timer_display = ""
        is_overdue = False
        action_label = "View feedback"
        status_label = "Faculty feedback available"
        kind = "feedback"
    return {
        "attempt": attempt,
        "version": attempt.version,
        "lesson": attempt.station.lesson,
        "course": attempt.station.lesson.course,
        "station_closed": attempt.station.status == PracticalStation.STATUS_CLOSED,
        "kind": kind,
        "status_label": status_label,
        "action_label": action_label,
        "timer_display": timer_display,
        "is_overdue": is_overdue,
        "reviewed_at": (
            attempt.faculty_review.reviewed_at
            if kind == "feedback"
            else None
        ),
    }


def faculty_pending_station_reviews_qs(user, *, course_id=None):
    """Access-scoped submitted station attempts awaiting formative faculty review.

    Matches faculty_station_review eligibility:
    - Assigned courses only (course__instructor=user).
    - Excludes in-progress runs (includes both finished awaiting self-assessment and
      self-assessed runs, clearly distinguished in UI).
    - Excludes already-reviewed attempts.
    - Excludes self-review (student == user).
    - Preserves historical enrolment records (submitted attempts stay reviewable
      even if the learner's enrolment later changes).
    """
    if not user or not user.is_authenticated or not is_faculty_user(user):
        return StationAttempt.objects.none()
    qs = (
        StationAttempt.objects.filter(
            station__lesson__course__instructor=user,
            faculty_review__isnull=True,
        )
        .exclude(status=StationAttempt.STATUS_IN_PROGRESS)
        .exclude(student=user)
        .select_related(
            "student",
            "version",
            "station",
            "station__lesson",
            "station__lesson__course",
        )
        .only(
            "id",
            "station_id",
            "version_id",
            "student_id",
            "status",
            "started_at",
            "finished_at",
            "elapsed_seconds",
            "is_late",
            "student__id",
            "student__username",
            "station__id",
            "station__lesson_id",
            "station__lesson__id",
            "station__lesson__title",
            "station__lesson__course_id",
            "station__lesson__course__id",
            "station__lesson__course__title",
            "version__id",
            "version__title",
            "version__version_number",
            "version__station_type",
            "version__duration_minutes",
        )
    )
    if course_id is not None:
        qs = qs.filter(station__lesson__course_id=course_id)
    return qs.order_by("finished_at", "pk")
