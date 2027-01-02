"""Competency bookmarks (MBBS-026), formative practice sets (MBBS-042), and revision queue (MBBS-047)."""

import json
import math
import uuid
from urllib.parse import urlencode

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db.models import Case, IntegerField, Q, Value, When
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST

from ..models import (
    Attempt,
    Competency,
    CompetencyBookmark,
    PracticeSet,
    PracticeSetAttempt,
    Question,
    Subject,
    Topic,
)
from ..services.access import accessible_lessons_qs
from ..services.assessments import evaluate_question_answer, public_hotspot_payload
from ..services.competency_progress import summarize_competency_progress
from ..services.revision import (
    due_revision_cards_qs,
    make_review_token,
    submit_revision_review,
)


def _parse_skip_ids(raw_skip):
    """Parse bounded comma-separated positive integer card IDs to defer in-session."""
    ids = []
    seen = set()
    for part in str(raw_skip or "").split(","):
        part = part.strip()
        if not part:
            continue
        try:
            val = int(part)
        except ValueError:
            continue
        if val > 0 and val not in seen:
            seen.add(val)
            ids.append(val)
        if len(ids) >= 100:
            break
    return ids


def _parse_page_number(raw_page):
    """Parse a positive 1-indexed page number; default to 1 on missing/invalid values."""
    try:
        val = int(str(raw_page or "").strip())
    except (TypeError, ValueError):
        return 1
    return val if val >= 1 else 1


def _revision_queue_url(*, page=1, skip_ids=()):
    """Build a local revision queue URL preserving validated page and bounded skip state."""
    base_url = reverse("revision_queue")
    params = []
    if page and page > 1:
        params.append(("page", str(page)))
    if skip_ids:
        params.append(("skip", ",".join(str(i) for i in skip_ids)))
    return f"{base_url}?{urlencode(params)}" if params else base_url


def _missed_competency_keys_for_user(user):
    """Extract competency stable keys ONLY from real assessed Attempt.answers snapshots."""
    missed = set()
    for answers in Attempt.objects.filter(student=user).values_list("answers", flat=True):
        if not isinstance(answers, list):
            continue
        for entry in answers:
            if isinstance(entry, dict) and not entry.get("passed"):
                for k in entry.get("competency_keys") or []:
                    missed.add(str(k))
    return missed


def _parse_subject_filter(raw_value):
    """Parse an edition-qualified '<edition>:<code'> or legacy '<code>' subject filter."""
    cleaned = (raw_value or "").strip()[:84]
    if not cleaned:
        return None, None
    if ":" in cleaned:
        ed_slug, subj_code = cleaned.split(":", 1)
        ed_slug = ed_slug.strip()
        subj_code = subj_code.strip()
        if not ed_slug or not subj_code:
            return None, "__invalid__"
        return ed_slug, subj_code
    return None, cleaned


def _catalogue_search(queryset, query, subject_code=None):
    if subject_code:
        ed_slug, subj_code = _parse_subject_filter(subject_code)
        if subj_code == "__invalid__":
            return queryset.none()
        if ed_slug:
            queryset = queryset.filter(
                subject__edition__slug__iexact=ed_slug,
                subject__code__iexact=subj_code,
            )
        else:
            queryset = queryset.filter(subject__code__iexact=subj_code)
    if query:
        queryset = queryset.filter(
            Q(code__icontains=query)
            | Q(wording__icontains=query)
            | Q(subject__code__iexact=query)
            | Q(subject__name__icontains=query)
            | Q(edition__slug__icontains=query)
        )
        return queryset.annotate(
            search_rank=Case(
                When(code__iexact=query, then=Value(0)),
                When(code__istartswith=f"{query}.", then=Value(1)),
                When(
                    Q(subject__code__iexact=query) | Q(subject__name__iexact=query),
                    then=Value(2),
                ),
                When(subject__name__icontains=query, then=Value(3)),
                When(code__istartswith=query, then=Value(4)),
                When(
                    Q(code__icontains=query) | Q(edition__slug__icontains=query),
                    then=Value(5),
                ),
                default=Value(6),
                output_field=IntegerField(),
            )
        ).order_by(
            "search_rank", "edition__slug", "subject__sort_order", "topic__seq", "code", "pk"
        )
    return queryset.order_by(
        "edition__slug", "subject__sort_order", "topic__seq", "code", "pk"
    )


@login_required
def competency_bookmarks(request):
    filter_missed = request.GET.get("filter") == "missed"
    missed_keys = _missed_competency_keys_for_user(request.user)
    saved = CompetencyBookmark.objects.filter(student=request.user, competency__is_active=True)
    missed_ids = [
        pk for pk, slug, code in saved.values_list(
            "competency_id", "competency__edition__slug", "competency__code"
        ) if f"{slug}:{code}" in missed_keys
    ]
    queue = saved.filter(competency_id__in=missed_ids) if filter_missed else saved
    saved_page = Paginator(
        queue.select_related("competency__edition", "competency__subject").order_by("-pk"), 20,
    ).get_page(request.GET.get("saved_page"))
    comps = [b.competency for b in saved_page]
    progress_map = summarize_competency_progress(request.user, comps)
    rows = [
        {"competency": c, "is_missed": c.stable_key in missed_keys, "progress": progress_map[c.pk]}
        for c in comps
    ]
    query = request.GET.get("q", "").strip()[:120]
    selected_subject = request.GET.get("subject", "").strip()[:84]
    subjects = list(
        Subject.objects.filter(competencies__is_active=True)
        .select_related("edition")
        .distinct()
        .order_by("edition__slug", "sort_order", "code")
    )
    for s in subjects:
        s.filter_key = f"{s.edition.slug}:{s.code}"
    selected_subject_key = ""
    if selected_subject:
        ed_slug, subj_code = _parse_subject_filter(selected_subject)
        if ed_slug and subj_code and subj_code != "__invalid__":
            selected_subject_key = f"{ed_slug}:{subj_code}".lower()
        elif subj_code and subj_code != "__invalid__":
            code_matches = [s for s in subjects if s.code.lower() == subj_code.lower()]
            if len(code_matches) == 1:
                selected_subject_key = code_matches[0].filter_key.lower()
    available = (
        Competency.objects.filter(is_active=True)
        .select_related("edition", "subject")
        .exclude(pk__in=saved.values("competency_id"))
    )
    page = Paginator(
        _catalogue_search(available, query, subject_code=selected_subject or None), 20
    ).get_page(request.GET.get("page"))
    return render(
        request,
        "learning/competency_bookmarks.html",
        {
            "rows": rows, "saved_page": saved_page,
            "filter_missed": filter_missed, "missed_count": len(missed_ids),
            "query": query, "selected_subject": selected_subject,
            "selected_subject_key": selected_subject_key,
            "subjects": subjects, "available_competencies": page,
        },
    )


@login_required
@require_POST
def competency_bookmark_toggle(request, competency_pk):
    competency = get_object_or_404(Competency, pk=competency_pk, is_active=True)
    action = (request.POST.get("action") or "toggle").strip().lower()
    if action == "save":
        CompetencyBookmark.objects.get_or_create(
            student=request.user, competency=competency
        )
        saved = True
    elif action == "remove":
        CompetencyBookmark.objects.filter(
            student=request.user, competency=competency
        ).delete()
        saved = False
    else:
        existing = CompetencyBookmark.objects.filter(
            student=request.user, competency=competency
        ).first()
        if existing:
            existing.delete()
            saved = False
        else:
            CompetencyBookmark.objects.create(
                student=request.user, competency=competency
            )
            saved = True

    if request.headers.get("Accept", "").startswith("application/json"):
        return JsonResponse({"competency_id": competency.pk, "saved": saved})
    messages.success(
        request,
        f"{'Saved' if saved else 'Removed'} competency bookmark {competency.code}.",
    )
    target = reverse("competency_bookmarks")
    if request.GET:
        target += "?" + request.GET.urlencode()
    return redirect(target)


def _practice_question_queryset(user, *, subject=None, topic=None, competency=None, core_only=False):
    lessons = accessible_lessons_qs(user)
    qs = Question.objects.select_related("lesson", "lesson__course").prefetch_related(
        "competencies__edition"
    ).filter(lesson__in=lessons)
    comp_filter = Q(competencies__is_active=True)
    if competency is not None:
        comp_filter &= Q(competencies=competency)
    if topic is not None:
        comp_filter &= Q(competencies__topic=topic)
    if subject is not None:
        comp_filter &= Q(competencies__subject=subject)
    if core_only:
        comp_filter &= Q(competencies__core_status="Y")
    if any([subject, topic, competency, core_only]):
        qs = qs.filter(comp_filter)
    return qs.distinct().order_by("pk")


class PracticeFilters(forms.Form):
    subject = forms.ModelChoiceField(Subject.objects.all(), required=False)
    topic = forms.ModelChoiceField(Topic.objects.select_related("subject"), required=False)
    competency = forms.ModelChoiceField(
        Competency.objects.filter(is_active=True), required=False
    )


@login_required
@require_http_methods(["GET", "POST"])
def practice_sets(request):
    subjects = list(Subject.objects.select_related("edition").order_by("edition__slug", "code"))
    topics = list(
        Topic.objects.select_related("subject__edition").order_by(
            "subject__edition__slug", "subject__code", "seq"
        )
    )
    query = request.GET.get("q", "").strip()[:120]
    competencies = Paginator(
        _catalogue_search(Competency.objects.select_related("edition").filter(is_active=True), query),
        100,
    ).get_page(request.GET.get("page"))
    error_message = ""
    if request.method == "POST":
        title = (request.POST.get("title") or "").strip()[:160] or "Formative practice set"
        filters = PracticeFilters(request.POST)
        core_only = request.POST.get("core_only") == "1"
        instant_rationale = request.POST.get("instant_rationale") == "1"
        try:
            count = max(1, min(50, int(request.POST.get("question_count") or 10)))
            timed = max(0, min(180, int(request.POST.get("timed_minutes") or 0)))
        except ValueError:
            error_message = "Question count and timer must be whole numbers."
            count, timed = 10, 0

        if not filters.is_valid():
            error_message = "Choose a valid subject, topic or active competency."

        if not error_message:
            subject = filters.cleaned_data["subject"]
            topic = filters.cleaned_data["topic"]
            competency = filters.cleaned_data["competency"]
            if subject and topic and topic.subject_id != subject.pk:
                error_message = "Selected topic does not belong to the selected subject."
            elif topic and competency and competency.topic_id != topic.pk:
                error_message = "Selected competency does not belong to the selected topic."
            elif subject and competency and competency.subject_id != subject.pk:
                error_message = "Selected competency does not belong to the selected subject."

        if not error_message:
            available = _practice_question_queryset(
                request.user,
                subject=subject,
                topic=topic,
                competency=competency,
                core_only=core_only,
            )
            if not available.exists():
                error_message = "No accessible published questions match those filters."
            else:
                edition_id = subject.edition_id if subject else None
                if topic:
                    edition_id = topic.subject.edition_id
                if competency:
                    edition_id = competency.edition_id
                pset = PracticeSet.objects.create(
                    owner=request.user,
                    title=title,
                    edition_id=edition_id,
                    subject=subject,
                    topic=topic,
                    competency=competency,
                    core_only=core_only,
                    question_count=count,
                    timed_minutes=timed,
                    instant_rationale=instant_rationale,
                )
                return redirect("practice_set_take", pk=pset.pk)

    saved_sets = list(PracticeSet.objects.filter(owner=request.user)[:15])
    recent_attempts = list(PracticeSetAttempt.objects.filter(student=request.user)[:10])
    return render(
        request,
        "learning/practice_sets.html",
        {
            "subjects": subjects,
            "topics": topics,
            "competencies": competencies,
            "query": query,
            "saved_sets": saved_sets,
            "recent_attempts": recent_attempts,
            "error_message": error_message,
        },
    )


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def practice_set_take(request, pk):
    pset = get_object_or_404(PracticeSet, pk=pk, owner=request.user)
    questions = list(
        _practice_question_queryset(
            request.user,
            subject=pset.subject,
            topic=pset.topic,
            competency=pset.competency,
            core_only=pset.core_only,
        )[: pset.question_count]
    )
    current_versions = {str(q.pk): q.version for q in questions}
    timer = None
    if pset.timed_minutes and questions:
        timer_key = f"{request.user.pk}:{pset.pk}"
        timers = request.session.get("practice_timers", {})
        now = timezone.now().timestamp()
        timer = timers.get(timer_key)
        if request.method == "POST" and (
            not timer or request.POST.get("timer_token") != timer["token"]
        ):
            messages.warning(request, "This timer is no longer active. Open the current practice set to try again.")
            return redirect("practice_set_take", pk=pset.pk)
        if not timer:
            timer = {"token": uuid.uuid4().hex, "started": now}
            timers[timer_key] = timer
            request.session["practice_timers"] = dict(list(timers.items())[-25:])
        elapsed = max(0, now - timer["started"])
        remaining = max(0, math.ceil(pset.timed_minutes * 60 - elapsed))
    form = forms.Form(request.POST if request.method == "POST" else None)
    items = []
    for q in questions:
        key = str(q.pk)
        if q.question_type == Question.TYPE_STRUCTURED:
            form.fields[key] = forms.CharField(
                label=q.prompt, widget=forms.Textarea(attrs={"rows": 3})
            )
            items.append({"field": form[key], "question": q, "type": "structured", "hotspot_json": None})
        elif q.question_type == Question.TYPE_HOTSPOT:
            payload = public_hotspot_payload(q)
            form.fields[key] = forms.ChoiceField(
                label=q.prompt,
                choices=[(s["id"], f"Marker {i + 1}") for i, s in enumerate(payload["spots"])],
                widget=forms.RadioSelect,
            )
            items.append({"field": form[key], "question": q, "type": "hotspot", "hotspot_json": json.dumps(payload)})
        else:
            form.fields[key] = forms.ChoiceField(
                label=q.prompt, choices=list(q.options.items()), widget=forms.RadioSelect
            )
            items.append({"field": form[key], "question": q, "type": "mcq", "hotspot_json": None})

    if request.method == "POST" and questions:
        raw_versions = request.POST.get("question_versions", "")
        if raw_versions or timer:
            try:
                submitted = json.loads(raw_versions)
            except ValueError:
                submitted = None
            if submitted != current_versions:
                if timer:
                    timers.pop(timer_key)
                    request.session["practice_timers"] = timers
                messages.warning(
                    request,
                    "One or more questions changed while you practised. Please review and submit again.",
                )
                return redirect("practice_set_take", pk=pset.pk)

    if questions and form.is_valid():
        answers = []
        try:
            for q in questions:
                answers.append(evaluate_question_answer(q, form.cleaned_data[str(q.pk)]))
        except ValidationError as exc:
            messages.error(request, exc.messages[0])
            return redirect("practice_set_take", pk=pset.pk)
        score = sum(1 for a in answers if a["passed"])
        attempt = PracticeSetAttempt.objects.create(
            student=request.user,
            practice_set=pset,
            title_snapshot=pset.title,
            score=score,
            total=len(answers),
            answers=answers,
        )
        if timer:
            timers.pop(timer_key)
            request.session["practice_timers"] = timers
        return render(
            request,
            "learning/practice_set_result.html",
            {
                "practice_set": pset,
                "attempt": attempt,
                "elapsed_seconds": math.ceil(elapsed) if timer else None,
                "over_time": timer and elapsed > pset.timed_minutes * 60,
                "answers": answers,
                "score": score,
                "total": len(answers),
            },
        )

    return render(
        request,
        "learning/practice_set_take.html",
        {
            "practice_set": pset,
            "form": form,
            "question_items": items,
            "question_versions_json": json.dumps(current_versions),
            "timer_token": timer["token"] if timer else "",
            "remaining_seconds": remaining if timer else None,
            "insufficient": len(questions) < pset.question_count and len(questions) > 0,
            "found_count": len(questions),
            "has_hotspot": any(q.question_type == Question.TYPE_HOTSPOT for q in questions),
        },
    )


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def revision_queue(request):
    now = timezone.now()
    raw_skip = request.POST.get("skip") if request.method == "POST" else request.GET.get("skip")
    raw_page = request.POST.get("page") if request.method == "POST" else request.GET.get("page")
    skipped_ids = _parse_skip_ids(raw_skip)
    skip_param = ",".join(str(i) for i in skipped_ids)
    page_num = _parse_page_number(raw_page)

    if request.method == "POST":
        outcome = submit_revision_review(
            request.user,
            card_id=request.POST.get("card_id"),
            question_id=request.POST.get("question_id"),
            question_version=request.POST.get("question_version"),
            review_token=request.POST.get("review_token"),
            raw_answer=request.POST.get("answer", ""),
            now=now,
        )
        status = outcome["status"]
        if status == "recorded":
            snap = outcome["snapshot"]
            excerpt = (snap["prompt"] or "").strip()
            if len(excerpt) > 80:
                excerpt = excerpt[:77] + "…"
            if snap["passed"]:
                messages.success(
                    request,
                    f"Reviewed “{excerpt}” — Correct! Moved from Box {outcome['previous_box']} "
                    f"to Box {outcome['new_box']}. {snap['explanation']}",
                )
            else:
                messages.info(
                    request,
                    f"Reviewed “{excerpt}” — Reset to Box 1 for tomorrow's review. "
                    f"{snap['explanation']}",
                )
        elif status == "invalid_answer":
            messages.error(request, outcome.get("error") or "Please provide a valid answer.")
        elif status == "version_changed":
            messages.warning(
                request,
                "This question was updated after you opened the queue. No changes were saved. Review the current version below.",
            )
        elif status == "not_due":
            messages.warning(
                request,
                "This card is no longer due (it may have been reviewed in another tab). No changes were saved.",
            )
        elif status == "stale":
            messages.warning(
                request,
                "This review form is outdated or incomplete. No changes were saved. Please review the current queue.",
            )
        elif status in ("not_found", "forbidden"):
            messages.warning(
                request,
                "That revision card is not available in your queue. No changes were saved.",
            )
        else:
            messages.error(
                request,
                "Could not process that review request. No changes were saved.",
            )
        remaining_after_post = due_revision_cards_qs(
            request.user, now=now, exclude_ids=skipped_ids or None
        ).count()
        max_page = max(1, math.ceil(remaining_after_post / 20))
        dest_page = min(page_num, max_page)
        return redirect(_revision_queue_url(page=dest_page, skip_ids=skipped_ids))

    all_due_qs = due_revision_cards_qs(request.user, now=now)
    total_due = all_due_qs.count() if skipped_ids else None
    remaining_qs = (
        all_due_qs.exclude(pk__in=skipped_ids) if skipped_ids else all_due_qs
    )
    page_obj = Paginator(remaining_qs, 20).get_page(page_num)
    if total_due is None:
        total_due = page_obj.paginator.count
    deferred_count = max(0, total_due - page_obj.paginator.count)

    card_items = []
    has_hotspot = False
    for c in page_obj:
        q = c.question
        is_hotspot = q.question_type == Question.TYPE_HOTSPOT
        spots = []
        hotspot_json = ""
        if is_hotspot:
            has_hotspot = True
            payload = public_hotspot_payload(q)
            spots = payload["spots"]
            hotspot_json = json.dumps(payload)
        already_skipped = c.pk in skipped_ids
        next_skip = skipped_ids if already_skipped else (skipped_ids + [c.pk])[-100:]
        remaining_after_defer = (
            page_obj.paginator.count
            if already_skipped
            else max(0, page_obj.paginator.count - 1)
        )
        defer_max_page = max(1, math.ceil(remaining_after_defer / 20))
        defer_page = min(page_obj.number, defer_max_page)
        defer_url = _revision_queue_url(page=defer_page, skip_ids=next_skip)
        card_items.append(
            {
                "card": c,
                "question": q,
                "is_hotspot": is_hotspot,
                "spots": spots,
                "hotspot_json": hotspot_json,
                "review_token": make_review_token(c),
                "defer_url": defer_url,
                "competencies": [comp for comp in q.competencies.all() if comp.is_active],
            }
        )
    return render(
        request,
        "learning/revision_queue.html",
        {
            "cards": card_items,
            "page_obj": page_obj,
            "has_hotspot": has_hotspot,
            "total_due": total_due,
            "deferred_count": deferred_count,
            "skip_param": skip_param,
            "skip_limit_reached": len(skipped_ids) >= 100,
        },
    )
