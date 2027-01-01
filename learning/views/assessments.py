"""Assessment quiz grading, image serving, result review, instructor reports, and question authoring."""

import json
import mimetypes
import uuid

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import transaction
from django.http import FileResponse, Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from ..forms import QuestionForm
from ..models import Attempt, LessonProgress, Question
from ..roles import is_admin_user, is_faculty_user
from ..services.access import (
    accessible_lesson_or_404,
    accessible_lessons_qs,
    faculty_lesson_or_404,
    faculty_question_or_404,
    is_enrolled_in_course,
)
from ..services.analytics import first_attempt_stats
from ..services.assessments import (
    evaluate_question_answer,
    evaluate_structured_answer as _evaluate_structured_answer,
    public_hotspot_payload,
)
from ..services.curriculum import next_study
from ..services.revision import record_attempt_revision_outcomes


def _versions_snapshot(questions):
    return {str(q.pk): q.version for q in questions}


def _build_quiz_form(questions, post_data=None):
    form = forms.Form(post_data)
    items = []
    for q in questions:
        key = str(q.pk)
        if q.question_type == Question.TYPE_STRUCTURED:
            form.fields[key] = forms.CharField(
                label=q.prompt,
                widget=forms.Textarea(
                    attrs={"rows": 3, "placeholder": "Write your structured response…"}
                ),
            )
            items.append({"field": form[key], "question": q, "type": "structured", "hotspot_json": None})
        elif q.question_type == Question.TYPE_HOTSPOT:
            payload = public_hotspot_payload(q)
            spot_choices = [
                (s["id"], f"Marker {i + 1}" + (f" — {s['clue']}" if s["clue"] else ""))
                for i, s in enumerate(payload["spots"])
            ]
            form.fields[key] = forms.ChoiceField(
                label=q.prompt,
                choices=spot_choices,
                widget=forms.RadioSelect,
            )
            items.append(
                {
                    "field": form[key],
                    "question": q,
                    "type": "hotspot",
                    "hotspot_json": json.dumps(payload),
                }
            )
        else:
            form.fields[key] = forms.ChoiceField(
                label=q.prompt, choices=list(q.options.items()), widget=forms.RadioSelect
            )
            items.append({"field": form[key], "question": q, "type": "mcq", "hotspot_json": None})
    return form, items


@require_http_methods(["GET", "POST"])
def quiz(request, pk):
    lesson = accessible_lesson_or_404(request.user, pk)
    enrolled = is_enrolled_in_course(request.user, lesson.course)
    questions = list(lesson.questions.prefetch_related("competencies__edition").order_by("pk"))
    current_versions = _versions_snapshot(questions)
    form, question_items = _build_quiz_form(
        questions, request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and questions:
        # Duplicate-submission guard via session token
        sub_token = (request.POST.get("submission_token") or "").strip()
        seen_tokens = request.session.get("quiz_submitted_tokens", {})
        if sub_token and sub_token in seen_tokens:
            return redirect("result", pk=seen_tokens[sub_token])

        # Stale-submission policy: reject cleanly if any question changed/added/deleted since form render
        raw_versions = request.POST.get("question_versions", "")
        if raw_versions:
            try:
                submitted_versions = json.loads(raw_versions)
            except ValueError:
                submitted_versions = None
            if submitted_versions != current_versions:
                messages.warning(
                    request,
                    "This quiz was updated while you had it open. Please review the current questions and submit again.",
                )
                fresh_form, fresh_items = _build_quiz_form(questions)
                return render(
                    request,
                    "learning/quiz.html",
                    {
                        "lesson": lesson,
                        "form": fresh_form,
                        "question_items": fresh_items,
                        "enrolled": enrolled,
                        "question_versions_json": json.dumps(current_versions),
                        "submission_token": uuid.uuid4().hex,
                        "has_hotspot": any(q.question_type == Question.TYPE_HOTSPOT for q in questions),
                    },
                )

    if questions and form.is_valid():
        answers = []
        try:
            for q in questions:
                answers.append(evaluate_question_answer(q, form.cleaned_data[str(q.pk)]))
        except ValidationError as exc:
            messages.error(request, exc.messages[0])
            return render(
                request,
                "learning/quiz.html",
                {
                    "lesson": lesson,
                    "form": form,
                    "question_items": question_items,
                    "enrolled": enrolled,
                    "question_versions_json": json.dumps(current_versions),
                    "submission_token": request.POST.get("submission_token") or uuid.uuid4().hex,
                    "has_hotspot": any(q.question_type == Question.TYPE_HOTSPOT for q in questions),
                },
            )
        score = sum(1 for a in answers if a["passed"])
        if enrolled:
            now = timezone.now()
            with transaction.atomic():
                attempt = Attempt.objects.create(
                    student=request.user, lesson=lesson, score=score, answers=answers
                )
                LessonProgress.objects.update_or_create(
                    student=request.user,
                    lesson=lesson,
                    defaults={
                        "completed": True,
                        "completed_at": now,
                        "client_updated_at": now,
                    },
                )
                record_attempt_revision_outcomes(attempt, now=now)
            sub_token = (request.POST.get("submission_token") or "").strip()
            if sub_token:
                seen_tokens = dict(request.session.get("quiz_submitted_tokens", {}))
                seen_tokens[sub_token] = attempt.pk
                if len(seen_tokens) > 25:
                    for old_k in list(seen_tokens.keys())[:-25]:
                        seen_tokens.pop(old_k, None)
                request.session["quiz_submitted_tokens"] = seen_tokens
            return redirect("result", pk=attempt.pk)
        return render(
            request,
            "learning/result.html",
            {
                "lesson": lesson,
                "answers": answers,
                "score": score,
                "following": next_study(request.user, lesson),
            },
        )
    return render(
        request,
        "learning/quiz.html",
        {
            "lesson": lesson,
            "form": form,
            "question_items": question_items,
            "enrolled": enrolled,
            "question_versions_json": json.dumps(current_versions),
            "submission_token": uuid.uuid4().hex,
            "has_hotspot": any(q.question_type == Question.TYPE_HOTSPOT for q in questions),
        },
    )


def question_image(request, pk):
    """Serve attached question images strictly through access checks (never publicly cached)."""
    q = get_object_or_404(Question.objects.select_related("lesson", "lesson__course"), pk=pk)
    if not q.image:
        raise Http404
    allowed = accessible_lessons_qs(request.user).filter(pk=q.lesson_id).exists()
    if not allowed and request.user.is_authenticated:
        if is_admin_user(request.user) or (
            is_faculty_user(request.user) and q.lesson.course.instructor_id == request.user.pk
        ):
            allowed = True
    if not allowed:
        raise Http404
    try:
        fh = q.image.open("rb")
    except OSError:
        raise Http404
    ctype = mimetypes.guess_type(q.image.name)[0] or "application/octet-stream"
    resp = FileResponse(fh, content_type=ctype)
    resp["Cache-Control"] = "private, no-store"
    resp["X-Content-Type-Options"] = "nosniff"
    return resp


@login_required
def result(request, pk):
    attempt = get_object_or_404(request.user.attempts.select_related("lesson"), pk=pk)
    return render(
        request,
        "learning/result.html",
        {
            "lesson": attempt.lesson,
            "score": attempt.score,
            "answers": attempt.answers,
            "saved": True,
            "following": next_study(request.user, attempt.lesson),
        },
    )


@login_required
def report(request, pk):
    if not is_faculty_user(request.user):
        raise Http404
    lesson = faculty_lesson_or_404(request.user, pk)
    count, missed, annotated = first_attempt_stats(lesson.attempts)
    active_student_ids = set(lesson.course.students.values_list("pk", flat=True))
    former_count = len(
        {row["attempt"].student_id for row in annotated} - active_student_ids
    )
    return render(
        request,
        "learning/report.html",
        {
            "lesson": lesson,
            "missed": missed.most_common(),
            "count": count,
            "former_count": former_count,
            "active_student_ids": active_student_ids,
            "attempts": [row["attempt"] for row in annotated],
            "annotated_attempts": annotated,
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_lesson_questions(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    lesson = faculty_lesson_or_404(request.user, pk)
    form = QuestionForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
    )
    if form.is_valid():
        with transaction.atomic():
            q = form.save(commit=False)
            q.lesson = lesson
            q.save()
            form.save_m2m()
        messages.success(request, "Question added to lesson.")
        return redirect("faculty_lesson_questions", pk=lesson.pk)

    return render(
        request,
        "learning/faculty_questions.html",
        {
            "lesson": lesson,
            "questions": lesson.questions.prefetch_related("competencies__edition").order_by("pk"),
            "form": form,
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_question_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    question = faculty_question_or_404(request.user, pk)
    form = QuestionForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
        instance=question,
    )
    if form.is_valid():
        with transaction.atomic():
            form.save()
        messages.success(
            request,
            "Question updated. Existing student grade snapshots are preserved.",
        )
        return redirect("faculty_lesson_questions", pk=question.lesson_id)
    return render(
        request,
        "learning/faculty_question_edit.html",
        {
            "question": question,
            "lesson": question.lesson,
            "form": form,
            "image_url": reverse("question_image", args=[question.pk]) if question.image else "",
        },
    )


@login_required
@require_POST
def faculty_question_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    question = faculty_question_or_404(request.user, pk)
    lesson_id = question.lesson_id
    question.delete()
    messages.success(request, "Question deleted. Past student attempts remain intact.")
    return redirect("faculty_lesson_questions", pk=lesson_id)
