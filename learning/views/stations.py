"""Instructor authoring, student timed practice, and separate faculty checklist review for OSCE/OSPE stations (MBBS-044)."""

import math
import mimetypes

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST

from ..models import (
    Course,
    PracticalStation,
    PracticalStationVersion,
    Question,
    StationAttempt,
    StationFacultyReview,
)
from ..roles import is_admin_user, is_faculty_user
from ..services.access import (
    accessible_lesson_or_404,
    faculty_lesson_or_404,
    is_enrolled_in_course,
)
from ..services.stations import (
    StationConflictError,
    checklist_to_text,
    close_station,
    create_station_with_initial_version,
    faculty_pending_station_reviews_qs,
    finish_station_attempt,
    format_duration_mmss,
    get_version_diagram_error,
    group_checklist_by_section,
    make_station_edit_token,
    parse_checklist_text,
    parse_sections_text,
    parse_station_edit_token,
    publish_station_version,
    save_station_version,
    sections_to_text,
    serialize_station_dashboard_row,
    start_or_resume_station_attempt,
    student_station_dashboard_qs,
    submit_faculty_checklist_review,
    submit_self_assessment,
)

ALLOWED_EDIT_ACTIONS = frozenset({"save", "save_publish", "publish", "close"})
STUDENT_HISTORY_PAGE_SIZE = 15
STUDENT_DASH_LIST_PAGE_SIZE = 20
FACULTY_ATTEMPTS_PAGE_SIZE = 25
FACULTY_VERSIONS_PAGE_SIZE = 10
FACULTY_REVIEWS_PAGE_SIZE = 20
ALLOWED_STUDENT_STATION_FILTERS = frozenset({"all", "active", "checklist", "feedback"})


def _faculty_lesson(user, pk):
    if not is_faculty_user(user):
        raise Http404
    return faculty_lesson_or_404(user, pk)


def _diagram_choices_qs(course):
    return (
        Question.objects.filter(lesson__course=course)
        .exclude(image="")
        .exclude(image__isnull=True)
        .select_related("lesson")
        .order_by("lesson__title", "pk")
    )


def _add_validation_errors(form, exc):
    if hasattr(exc, "error_dict"):
        for field_name, msgs in exc.message_dict.items():
            target = field_name if field_name in form.fields else None
            for msg in msgs:
                form.add_error(target, msg)
    else:
        for msg in exc.messages:
            form.add_error(None, msg)


class StationAuthorForm(forms.Form):
    version_token = forms.CharField(widget=forms.HiddenInput, required=False, max_length=64)
    title = forms.CharField(max_length=160, label="Station title")
    station_type = forms.ChoiceField(
        choices=PracticalStationVersion.TYPE_CHOICES, label="Station type"
    )
    duration_minutes = forms.IntegerField(
        min_value=1,
        max_value=120,
        initial=5,
        label="Duration (minutes)",
        help_text="Enter a whole number between 1 and 120.",
    )
    instructions = forms.CharField(
        max_length=3000,
        label="Candidate instructions",
        widget=forms.Textarea(attrs={"rows": 4}),
    )
    sections_text = forms.CharField(
        label="Ordered sections",
        widget=forms.Textarea(attrs={"rows": 4}),
        help_text="One section per line: Section title | Optional task instructions (1–10 sections).",
    )
    checklist_text = forms.CharField(
        label="Ordered checklist items",
        widget=forms.Textarea(attrs={"rows": 6}),
        help_text="One item per line: Section # | Checklist item | Optional note (1–30 items).",
    )
    debrief = forms.CharField(
        max_length=4000,
        label="Post-attempt debrief",
        widget=forms.Textarea(attrs={"rows": 4}),
        help_text="Hidden from learners until after they finish and submit self-assessment.",
    )
    diagram_question = forms.ModelChoiceField(
        queryset=Question.objects.none(),
        required=False,
        label="Optional diagram from this course",
        empty_label="None (text-only station)",
        help_text="Copies an authorised course question image into this immutable version.",
    )
    diagram_alt = forms.CharField(
        max_length=240,
        required=False,
        label="Diagram accessible description (alt text)",
        help_text="Describe the diagram without giving away the answer.",
    )
    keep_existing_diagram = forms.BooleanField(
        required=False,
        initial=True,
        label="Keep current diagram if no new diagram is chosen",
    )

    def __init__(self, *args, course=None, has_existing_diagram=False, **kwargs):
        super().__init__(*args, **kwargs)
        if course is not None:
            self.fields["diagram_question"].queryset = _diagram_choices_qs(course)
        if not has_existing_diagram:
            self.fields["keep_existing_diagram"].widget = forms.HiddenInput()
            self.fields["keep_existing_diagram"].initial = False
        self._has_existing_diagram = has_existing_diagram

    def clean(self):
        cleaned = super().clean()
        sections_raw = cleaned.get("sections_text", "")
        checklist_raw = cleaned.get("checklist_text", "")
        sections = None
        try:
            sections = parse_sections_text(sections_raw)
            cleaned["parsed_sections"] = sections
        except ValidationError as exc:
            self.add_error("sections_text", exc.messages[0])
        if sections is not None:
            try:
                cleaned["parsed_checklist"] = parse_checklist_text(checklist_raw, sections)
            except ValidationError as exc:
                self.add_error("checklist_text", exc.messages[0])
        dq = cleaned.get("diagram_question")
        alt = (cleaned.get("diagram_alt") or "").strip()
        if dq is not None and not (alt or (dq.image_alt or "").strip()):
            self.add_error(
                "diagram_alt",
                "Provide accessible description text for the selected diagram.",
            )
        if dq is None and self._has_existing_diagram and cleaned.get("keep_existing_diagram"):
            if not alt:
                self.add_error(
                    "diagram_alt",
                    "Keep or enter accessible description text for the current diagram.",
                )
        return cleaned


class SelfAssessmentForm(forms.Form):
    def __init__(self, checklist_items, data=None):
        super().__init__(data)
        self.item_fields = []
        for item in checklist_items or []:
            fname = f"item_{item['id']}"
            self.fields[fname] = forms.ChoiceField(
                label=item["text"],
                choices=[("done", "Completed"), ("missed", "Missed / Needs practice")],
                widget=forms.RadioSelect,
                required=True,
            )
            self.item_fields.append((item, self[fname]))
        self.fields["self_notes"] = forms.CharField(
            label="Personal reflection notes (optional)",
            max_length=2000,
            required=False,
            widget=forms.Textarea(attrs={"rows": 3}),
        )


class FacultyChecklistReviewForm(forms.Form):
    def __init__(self, checklist_items, data=None):
        super().__init__(data)
        self.item_rows = []
        for item in checklist_items or []:
            sname = f"status_{item['id']}"
            cname = f"comment_{item['id']}"
            self.fields[sname] = forms.ChoiceField(
                label=item["text"],
                choices=[
                    ("met", "Met"),
                    ("needs_work", "Needs work"),
                    ("not_observed", "Not observed"),
                ],
                widget=forms.RadioSelect,
                required=True,
            )
            self.fields[cname] = forms.CharField(
                label=f"Comment for: {item['text']}",
                max_length=300,
                required=False,
            )
            self.item_rows.append((item, self[sname], self[cname]))
        self.fields["feedback"] = forms.CharField(
            label="Overall formative feedback",
            max_length=3000,
            widget=forms.Textarea(attrs={"rows": 4}),
            required=True,
        )

    def clean_feedback(self):
        val = (self.cleaned_data.get("feedback") or "").strip()
        if not val:
            raise forms.ValidationError("Provide written formative feedback.")
        return val


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def faculty_lesson_stations(request, pk):
    lesson = _faculty_lesson(request.user, pk)
    form = StationAuthorForm(
        request.POST if request.method == "POST" else None,
        course=lesson.course,
        has_existing_diagram=False,
    )
    if request.method == "POST" and form.is_valid():
        cd = form.cleaned_data
        try:
            station, _ = create_station_with_initial_version(
                lesson,
                author=request.user,
                title=cd["title"],
                station_type=cd["station_type"],
                instructions=cd["instructions"],
                duration_minutes=cd["duration_minutes"],
                sections=cd["parsed_sections"],
                checklist_items=cd["parsed_checklist"],
                debrief=cd["debrief"],
                diagram_question=cd["diagram_question"],
                diagram_alt=cd["diagram_alt"],
            )
        except ValidationError as exc:
            _add_validation_errors(form, exc)
        else:
            messages.success(
                request,
                "Draft station created. Preview it before publishing to this course.",
            )
            return redirect("faculty_station_edit", pk=lesson.pk, station_id=station.pk)

    station_rows = []
    stations = list(
        lesson.practical_stations.select_related("published_version").prefetch_related(
            "versions"
        )
    )
    for st in stations:
        latest = st.versions.first()
        has_unpublished_draft = bool(
            st.status == PracticalStation.STATUS_PUBLISHED
            and st.published_version_id
            and latest is not None
            and st.published_version_id != latest.pk
        )
        station_rows.append(
            {
                "station": st,
                "latest": latest,
                "has_unpublished_draft": has_unpublished_draft,
                "attempt_count": st.attempts.count(),
            }
        )
    return render(
        request,
        "learning/faculty_stations.html",
        {
            "lesson": lesson,
            "station_rows": station_rows,
            "form": form,
        },
    )


def _render_station_edit(
    request,
    lesson,
    station,
    latest,
    form,
    *,
    status_code=200,
    conflict_info=None,
    action_error="",
):
    attempts_qs = (
        station.attempts.select_related("student", "version", "faculty_review")
        .order_by("-started_at", "-pk")
    )
    versions_qs = station.versions.order_by("-version_number", "-pk")
    attempts_page = Paginator(attempts_qs, FACULTY_ATTEMPTS_PAGE_SIZE).get_page(
        request.GET.get("page")
    )
    versions_page = Paginator(versions_qs, FACULTY_VERSIONS_PAGE_SIZE).get_page(
        request.GET.get("ver_page")
    )
    has_unpublished_draft = bool(
        station.status == PracticalStation.STATUS_PUBLISHED
        and station.published_version_id
        and latest is not None
        and station.published_version_id != latest.pk
    )
    diagram_error = get_version_diagram_error(latest)
    return render(
        request,
        "learning/faculty_station_edit.html",
        {
            "lesson": lesson,
            "station": station,
            "latest": latest,
            "edit_token": make_station_edit_token(station, latest),
            "form": form,
            "versions_page": versions_page,
            "versions": versions_page,
            "attempts_page": attempts_page,
            "has_unpublished_draft": has_unpublished_draft,
            "conflict_info": conflict_info,
            "action_error": action_error,
            "diagram_error": diagram_error,
        },
        status=status_code,
    )


def _conflict_context(station, latest, submitted_token, submitted_title="", reason="conflict"):
    parsed = parse_station_edit_token(submitted_token)
    return {
        "reason": reason,
        "message": (
            "Missing or invalid edit state. Reload the latest version before saving, publishing, or closing."
            if reason == "missing_token"
            else "This station was updated in another tab or session. Your unsaved input has been preserved below and was not saved over the newer version."
        ),
        "submitted_title": submitted_title,
        "submitted_token": submitted_token,
        "submitted_version_id": parsed[0] if parsed else None,
        "submitted_revision": parsed[1] if parsed else None,
        "current_version": latest,
        "current_station": station,
    }


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def faculty_station_edit(request, pk, station_id):
    lesson = _faculty_lesson(request.user, pk)
    station = get_object_or_404(
        PracticalStation.objects.select_related("published_version"),
        pk=station_id,
        lesson=lesson,
    )
    latest = station.versions.order_by("-version_number", "-pk").first()
    if latest is None:
        raise Http404
    has_existing_diagram = bool(latest.diagram_image)
    current_token = make_station_edit_token(station, latest)

    initial = {
        "version_token": current_token,
        "title": latest.title,
        "station_type": latest.station_type,
        "duration_minutes": latest.duration_minutes,
        "instructions": latest.instructions,
        "sections_text": sections_to_text(latest.sections),
        "checklist_text": checklist_to_text(latest.checklist_items),
        "debrief": latest.debrief,
        "diagram_alt": latest.diagram_alt,
        "keep_existing_diagram": has_existing_diagram,
    }

    if request.method == "POST":
        action = (request.POST.get("action") or "").strip()
        raw_token = (request.POST.get("version_token") or "").strip()

        if action not in ALLOWED_EDIT_ACTIONS:
            form = StationAuthorForm(
                initial=initial,
                course=lesson.course,
                has_existing_diagram=has_existing_diagram,
            )
            return _render_station_edit(
                request,
                lesson,
                station,
                latest,
                form,
                status_code=400,
                action_error="Unknown station action requested. No changes were saved.",
            )

        if action == "publish":
            try:
                _, published_ver = publish_station_version(
                    station, expected_token=raw_token
                )
            except StationConflictError as exc:
                cur_station = exc.current_station or station
                cur_latest = exc.current_version or latest
                form = StationAuthorForm(
                    initial={
                        "version_token": raw_token,
                        "title": cur_latest.title,
                        "station_type": cur_latest.station_type,
                        "duration_minutes": cur_latest.duration_minutes,
                        "instructions": cur_latest.instructions,
                        "sections_text": sections_to_text(cur_latest.sections),
                        "checklist_text": checklist_to_text(cur_latest.checklist_items),
                        "debrief": cur_latest.debrief,
                        "diagram_alt": cur_latest.diagram_alt,
                        "keep_existing_diagram": bool(cur_latest.diagram_image),
                    },
                    course=lesson.course,
                    has_existing_diagram=bool(cur_latest.diagram_image),
                )
                return _render_station_edit(
                    request,
                    lesson,
                    cur_station,
                    cur_latest,
                    form,
                    status_code=409,
                    conflict_info=_conflict_context(
                        cur_station, cur_latest, raw_token, reason=exc.reason
                    ),
                )
            except ValidationError as exc:
                form = StationAuthorForm(
                    initial=initial,
                    course=lesson.course,
                    has_existing_diagram=has_existing_diagram,
                )
                return _render_station_edit(
                    request,
                    lesson,
                    station,
                    latest,
                    form,
                    status_code=200,
                    action_error=exc.messages[0],
                )
            messages.success(
                request,
                f"Published version {published_ver.version_number} for enrolled learners in {lesson.course.title}.",
            )
            return redirect("faculty_station_edit", pk=lesson.pk, station_id=station.pk)

        if action == "close":
            try:
                close_station(station, expected_token=raw_token)
            except StationConflictError as exc:
                cur_station = exc.current_station or station
                cur_latest = exc.current_version or latest
                form = StationAuthorForm(
                    initial={
                        "version_token": raw_token,
                        "title": cur_latest.title,
                        "station_type": cur_latest.station_type,
                        "duration_minutes": cur_latest.duration_minutes,
                        "instructions": cur_latest.instructions,
                        "sections_text": sections_to_text(cur_latest.sections),
                        "checklist_text": checklist_to_text(cur_latest.checklist_items),
                        "debrief": cur_latest.debrief,
                        "diagram_alt": cur_latest.diagram_alt,
                        "keep_existing_diagram": bool(cur_latest.diagram_image),
                    },
                    course=lesson.course,
                    has_existing_diagram=bool(cur_latest.diagram_image),
                )
                return _render_station_edit(
                    request,
                    lesson,
                    cur_station,
                    cur_latest,
                    form,
                    status_code=409,
                    conflict_info=_conflict_context(
                        cur_station, cur_latest, raw_token, reason=exc.reason
                    ),
                )
            messages.success(
                request,
                "Station closed to new attempts. In-progress runs and historical records are preserved.",
            )
            return redirect("faculty_station_edit", pk=lesson.pk, station_id=station.pk)

        form = StationAuthorForm(
            request.POST,
            course=lesson.course,
            has_existing_diagram=has_existing_diagram,
        )
        # Reject missing or stale edit state early with preserved input and 409;
        # save_station_version re-verifies the exact same token under DB row lock.
        parsed_token = parse_station_edit_token(raw_token)
        if parsed_token is None or parsed_token != (latest.pk, station.edit_revision):
            reason = "missing_token" if parsed_token is None else "conflict"
            return _render_station_edit(
                request,
                lesson,
                station,
                latest,
                form,
                status_code=409,
                conflict_info=_conflict_context(
                    station,
                    latest,
                    raw_token,
                    submitted_title=(request.POST.get("title") or "").strip(),
                    reason=reason,
                ),
            )

        if form.is_valid():
            cd = form.cleaned_data
            try:
                ver = save_station_version(
                    station,
                    author=request.user,
                    title=cd["title"],
                    station_type=cd["station_type"],
                    instructions=cd["instructions"],
                    duration_minutes=cd["duration_minutes"],
                    sections=cd["parsed_sections"],
                    checklist_items=cd["parsed_checklist"],
                    debrief=cd["debrief"],
                    diagram_question=cd["diagram_question"],
                    diagram_alt=cd["diagram_alt"],
                    keep_existing_diagram=cd["keep_existing_diagram"],
                    previous_version=latest,
                    publish=(action == "save_publish"),
                    expected_token=raw_token,
                    require_token=True,
                )
            except StationConflictError as exc:
                cur_station = exc.current_station or station
                cur_latest = exc.current_version or latest
                return _render_station_edit(
                    request,
                    lesson,
                    cur_station,
                    cur_latest,
                    form,
                    status_code=409,
                    conflict_info=_conflict_context(
                        cur_station,
                        cur_latest,
                        raw_token,
                        submitted_title=cd.get("title", ""),
                        reason=exc.reason,
                    ),
                )
            except ValidationError as exc:
                _add_validation_errors(form, exc)
            else:
                if action == "save_publish":
                    messages.success(
                        request,
                        f"Saved and published version {ver.version_number}. Earlier attempts remain unchanged.",
                    )
                else:
                    messages.success(
                        request,
                        f"Saved version {ver.version_number}. Earlier attempts remain unchanged.",
                    )
                return redirect("faculty_station_edit", pk=lesson.pk, station_id=station.pk)
    else:
        form = StationAuthorForm(
            initial=initial,
            course=lesson.course,
            has_existing_diagram=has_existing_diagram,
        )

    return _render_station_edit(request, lesson, station, latest, form)


@never_cache
@login_required
@require_http_methods(["GET"])
def faculty_station_preview(request, pk, station_id):
    lesson = _faculty_lesson(request.user, pk)
    station = get_object_or_404(
        PracticalStation.objects.select_related("published_version"),
        pk=station_id,
        lesson=lesson,
    )
    ver_id = request.GET.get("version")
    latest = station.versions.order_by("-version_number", "-pk").first()
    if ver_id:
        try:
            ver_pk = int(ver_id)
        except ValueError:
            raise Http404
        version = get_object_or_404(PracticalStationVersion, pk=ver_pk, station=station)
    else:
        version = latest
        if version is None:
            raise Http404
    is_live = (
        station.status == PracticalStation.STATUS_PUBLISHED
        and station.published_version_id == version.pk
    )
    is_unpublished_draft = (
        station.status == PracticalStation.STATUS_DRAFT
        or (
            station.status == PracticalStation.STATUS_PUBLISHED
            and latest is not None
            and version.pk == latest.pk
            and station.published_version_id != version.pk
        )
    )
    return render(
        request,
        "learning/faculty_station_preview.html",
        {
            "lesson": lesson,
            "station": station,
            "version": version,
            "is_live": is_live,
            "is_unpublished_draft": is_unpublished_draft,
            "grouped_sections": group_checklist_by_section(version),
            "diagram_error": get_version_diagram_error(version),
        },
    )


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def faculty_station_review(request, pk, station_id, attempt_id):
    lesson = _faculty_lesson(request.user, pk)
    station = get_object_or_404(PracticalStation, pk=station_id, lesson=lesson)
    attempt = get_object_or_404(
        StationAttempt.objects.select_related("student", "version"),
        pk=attempt_id,
        station=station,
    )
    if attempt.student_id == request.user.pk:
        raise Http404
    if attempt.status == StationAttempt.STATUS_IN_PROGRESS:
        messages.warning(
            request,
            "This practice run is still in progress and cannot be reviewed yet.",
        )
        return redirect("faculty_station_edit", pk=lesson.pk, station_id=station.pk)

    existing_review = (
        StationFacultyReview.objects.select_related("reviewer", "station_version")
        .filter(attempt=attempt)
        .first()
    )
    form = None
    if existing_review is None:
        form = FacultyChecklistReviewForm(
            attempt.version.checklist_items,
            request.POST if request.method == "POST" else None,
        )
        if request.method == "POST" and form.is_valid():
            cd = form.cleaned_data
            results = {
                item["id"]: {
                    "status": cd[f"status_{item['id']}"],
                    "comment": cd[f"comment_{item['id']}"],
                }
                for item in attempt.version.checklist_items or []
            }
            review, status = submit_faculty_checklist_review(
                attempt,
                reviewer=request.user,
                results=results,
                feedback=cd["feedback"],
            )
            if status == "saved":
                messages.success(request, "Separate faculty checklist feedback saved.")
            elif status == "already_reviewed":
                messages.warning(request, "A final faculty review has already been saved.")
            else:
                messages.error(request, "Please complete all checklist items and feedback.")
            return redirect(
                "faculty_station_review",
                pk=lesson.pk,
                station_id=station.pk,
                attempt_id=attempt.pk,
            )

    return render(
        request,
        "learning/faculty_station_review.html",
        {
            "lesson": lesson,
            "station": station,
            "attempt": attempt,
            "version": attempt.version,
            "existing_review": existing_review,
            "form": form,
        },
    )


def _student_lesson_or_404(user, pk):
    lesson = accessible_lesson_or_404(user, pk)
    if lesson.course.instructor_id == user.pk or not is_enrolled_in_course(user, lesson.course):
        raise Http404
    return lesson


def _attempt_timer_info(attempt, now):
    remaining_seconds = max(0, math.ceil((attempt.deadline_at - now).total_seconds()))
    is_overdue = now > attempt.deadline_at
    return {
        "remaining_seconds": remaining_seconds,
        "remaining_display": format_duration_mmss(remaining_seconds),
        "is_overdue": is_overdue,
    }


@never_cache
@login_required
@require_http_methods(["GET"])
def lesson_stations(request, pk):
    lesson = _student_lesson_or_404(request.user, pk)
    now = timezone.now()
    published = list(
        lesson.practical_stations.filter(
            status=PracticalStation.STATUS_PUBLISHED,
            published_version__isnull=False,
        ).select_related("published_version")
    )
    active_attempts = list(
        StationAttempt.objects.filter(
            student=request.user,
            station__lesson=lesson,
            status=StationAttempt.STATUS_IN_PROGRESS,
        ).select_related("version", "station")
    )
    active_map = {att.station_id: att for att in active_attempts}

    unfinished_qs = (
        StationAttempt.objects.filter(
            student=request.user,
            station__lesson=lesson,
            status=StationAttempt.STATUS_FINISHED,
        )
        .select_related("version", "station")
        .order_by("-finished_at", "-pk")
    )
    unfinished_sa_count = unfinished_qs.count()
    unfinished_sa_items = list(unfinished_qs[:10]) if unfinished_sa_count else []

    history_qs = (
        StationAttempt.objects.filter(
            student=request.user,
            station__lesson=lesson,
        )
        .exclude(status=StationAttempt.STATUS_IN_PROGRESS)
        .select_related("version", "station", "faculty_review")
        .order_by("-started_at", "-pk")
    )
    page_obj = Paginator(history_qs, STUDENT_HISTORY_PAGE_SIZE).get_page(
        request.GET.get("page")
    )

    station_cards = []
    published_ids = set()
    for st in published:
        published_ids.add(st.pk)
        active = active_map.get(st.pk)
        display_version = active.version if active is not None else st.published_version
        timer_info = _attempt_timer_info(active, now) if active is not None else None
        has_newer_version = bool(
            active is not None
            and st.published_version_id
            and active.version_id != st.published_version_id
        )
        station_cards.append(
            {
                "station": st,
                "version": display_version,
                "published_version": st.published_version,
                "active_attempt": active,
                "timer_info": timer_info,
                "has_newer_version": has_newer_version,
            }
        )
    # Also surface any in-progress attempt on a station that was subsequently closed
    closed_active = [
        {
            "attempt": att,
            "version": att.version,
            "timer_info": _attempt_timer_info(att, now),
        }
        for att in active_attempts
        if att.station_id not in published_ids
    ]
    return render(
        request,
        "learning/lesson_stations.html",
        {
            "lesson": lesson,
            "station_cards": station_cards,
            "closed_active": closed_active,
            "unfinished_sa_count": unfinished_sa_count,
            "unfinished_sa_items": unfinished_sa_items,
            "history": page_obj,
            "page_obj": page_obj,
        },
    )


@never_cache
@login_required
@require_POST
def station_start(request, station_id):
    station = get_object_or_404(
        PracticalStation.objects.select_related("lesson", "lesson__course", "published_version"),
        pk=station_id,
    )
    _student_lesson_or_404(request.user, station.lesson_id)
    attempt, created = start_or_resume_station_attempt(
        request.user, station, now=timezone.now()
    )
    if attempt is None:
        messages.warning(request, "This practical station is not currently open for new practice runs.")
        return redirect("lesson_stations", pk=station.lesson_id)
    if not created:
        messages.info(request, "Resuming your active practice run (timer continues from when you started).")
    return redirect("station_attempt", attempt_id=attempt.pk)


def _owned_attempt_or_404(user, attempt_id):
    attempt = get_object_or_404(
        StationAttempt.objects.select_related(
            "station", "station__lesson", "station__lesson__course", "version"
        ),
        pk=attempt_id,
        student=user,
    )
    # Re-check active enrolment on every read and write.
    if (
        not attempt.station.lesson.published
        or attempt.station.lesson.course.instructor_id == user.pk
        or not is_enrolled_in_course(user, attempt.station.lesson.course)
    ):
        raise Http404
    return attempt


@never_cache
@login_required
@require_http_methods(["GET"])
def station_attempt(request, attempt_id):
    attempt = _owned_attempt_or_404(request.user, attempt_id)
    if attempt.status == StationAttempt.STATUS_FINISHED:
        return redirect("station_self_assess", attempt_id=attempt.pk)
    if attempt.status == StationAttempt.STATUS_SELF_ASSESSED:
        return redirect("station_result", attempt_id=attempt.pk)

    now = timezone.now()
    timer_info = _attempt_timer_info(attempt, now)
    return render(
        request,
        "learning/station_attempt.html",
        {
            "lesson": attempt.station.lesson,
            "station": attempt.station,
            "attempt": attempt,
            "version": attempt.version,
            "grouped_sections": group_checklist_by_section(attempt.version),
            "remaining_seconds": timer_info["remaining_seconds"],
            "remaining_display": timer_info["remaining_display"],
            "server_now_ms": int(now.timestamp() * 1000),
            "deadline_ms": int(attempt.deadline_at.timestamp() * 1000),
            "is_overdue": timer_info["is_overdue"],
        },
    )


@never_cache
@login_required
@require_POST
def station_finish(request, attempt_id):
    attempt = _owned_attempt_or_404(request.user, attempt_id)
    locked, transitioned = finish_station_attempt(attempt, now=timezone.now())
    if transitioned:
        if locked.is_late:
            messages.info(
                request,
                "Practice run finished after the target time (marked as late for practice). Complete your self-assessment to unlock the debrief.",
            )
        else:
            messages.success(
                request,
                "Practice run finished. Complete your self-assessment to unlock the debrief.",
            )
    if locked.status == StationAttempt.STATUS_SELF_ASSESSED:
        return redirect("station_result", attempt_id=locked.pk)
    return redirect("station_self_assess", attempt_id=locked.pk)


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def station_self_assess(request, attempt_id):
    attempt = _owned_attempt_or_404(request.user, attempt_id)
    if attempt.status == StationAttempt.STATUS_IN_PROGRESS:
        return redirect("station_attempt", attempt_id=attempt.pk)
    if attempt.status == StationAttempt.STATUS_SELF_ASSESSED:
        return redirect("station_result", attempt_id=attempt.pk)

    form = SelfAssessmentForm(
        attempt.version.checklist_items,
        request.POST if request.method == "POST" else None,
    )
    if request.method == "POST" and form.is_valid():
        ratings = {
            item["id"]: form.cleaned_data[f"item_{item['id']}"]
            for item in attempt.version.checklist_items or []
        }
        _, status = submit_self_assessment(
            attempt,
            ratings=ratings,
            self_notes=form.cleaned_data.get("self_notes", ""),
            now=timezone.now(),
        )
        if status == "saved":
            messages.success(request, "Self-assessment saved. Your debrief is now available below.")
        return redirect("station_result", attempt_id=attempt.pk)

    return render(
        request,
        "learning/station_self_assess.html",
        {
            "lesson": attempt.station.lesson,
            "station": attempt.station,
            "attempt": attempt,
            "version": attempt.version,
            "form": form,
        },
    )


@never_cache
@login_required
@require_http_methods(["GET"])
def station_result(request, attempt_id):
    attempt = _owned_attempt_or_404(request.user, attempt_id)
    if attempt.status == StationAttempt.STATUS_IN_PROGRESS:
        return redirect("station_attempt", attempt_id=attempt.pk)
    if attempt.status == StationAttempt.STATUS_FINISHED:
        return redirect("station_self_assess", attempt_id=attempt.pk)

    faculty_review = (
        StationFacultyReview.objects.select_related("reviewer", "station_version")
        .filter(attempt=attempt)
        .first()
    )
    can_retry = (
        attempt.station.status == PracticalStation.STATUS_PUBLISHED
        and attempt.station.published_version_id is not None
    )
    return render(
        request,
        "learning/station_result.html",
        {
            "lesson": attempt.station.lesson,
            "station": attempt.station,
            "attempt": attempt,
            "version": attempt.version,
            "faculty_review": faculty_review,
            "can_retry": can_retry,
            "total_items": len(attempt.self_assessment or []),
        },
    )


def station_version_image(request, version_id):
    """Serve immutable station diagram images strictly through access checks."""
    if not request.user.is_authenticated:
        raise Http404
    version = get_object_or_404(
        PracticalStationVersion.objects.select_related(
            "station", "station__lesson", "station__lesson__course"
        ),
        pk=version_id,
    )
    if not version.diagram_image:
        raise Http404
    lesson = version.station.lesson
    course = lesson.course
    allowed = False
    if is_admin_user(request.user):
        allowed = True
    elif is_faculty_user(request.user) and course.instructor_id == request.user.pk:
        allowed = True
    elif lesson.published and is_enrolled_in_course(request.user, course):
        if (
            version.station.status == PracticalStation.STATUS_PUBLISHED
            and version.station.published_version_id == version.pk
        ):
            allowed = True
        elif StationAttempt.objects.filter(
            student=request.user, version=version
        ).exists():
            allowed = True
    if not allowed:
        raise Http404
    try:
        fh = version.diagram_image.open("rb")
    except OSError:
        raise Http404
    ctype = mimetypes.guess_type(version.diagram_image.name)[0] or "application/octet-stream"
    resp = FileResponse(fh, content_type=ctype)
    resp["Cache-Control"] = "private, no-store"
    resp["X-Content-Type-Options"] = "nosniff"
    return resp


@never_cache
@login_required
@require_http_methods(["GET"])
def student_stations_list(request):
    """Paginated student view of active station runs, checklists due, and faculty feedback."""
    raw_filter = (request.GET.get("filter") or "all").strip().lower()
    active_filter = raw_filter if raw_filter in ALLOWED_STUDENT_STATION_FILTERS else "all"
    now = timezone.now()
    qs = student_station_dashboard_qs(request.user, filter_kind=active_filter)
    page_obj = Paginator(qs, STUDENT_DASH_LIST_PAGE_SIZE).get_page(request.GET.get("page"))
    rows = [serialize_station_dashboard_row(att, now) for att in page_obj]
    return render(
        request,
        "learning/student_stations_list.html",
        {
            "rows": rows,
            "page_obj": page_obj,
            "active_filter": active_filter,
        },
    )


@never_cache
@login_required
@require_http_methods(["GET"])
def faculty_station_reviews_queue(request):
    """Paginated queue of submitted practical station runs awaiting formative review."""
    if not is_faculty_user(request.user):
        raise Http404
    assigned_courses = list(
        Course.objects.filter(instructor=request.user).order_by("title", "pk")
    )
    allowed_course_ids = {c.pk for c in assigned_courses}
    selected_course_id = None
    raw_course = (request.GET.get("course") or "").strip()
    if raw_course:
        try:
            cid = int(raw_course)
        except ValueError:
            cid = None
        if cid in allowed_course_ids:
            selected_course_id = cid
    qs = faculty_pending_station_reviews_qs(request.user, course_id=selected_course_id)
    page_obj = Paginator(qs, FACULTY_REVIEWS_PAGE_SIZE).get_page(request.GET.get("page"))
    return render(
        request,
        "learning/faculty_station_reviews.html",
        {
            "courses": assigned_courses,
            "selected_course_id": selected_course_id,
            "page_obj": page_obj,
            "pending_count": page_obj.paginator.count,
        },
    )
