"""Assessment quiz grading, result review, instructor reports, and question authoring."""

import math
import re

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from ..forms import QuestionForm
from ..models import Attempt, LessonProgress, Question
from ..roles import is_faculty_user
from ..services.access import (
    accessible_lesson_or_404,
    faculty_lesson_or_404,
    faculty_question_or_404,
    is_enrolled_in_course,
)
from ..services.analytics import first_attempt_stats
from ..services.curriculum import next_study


def _evaluate_structured_answer(question, response_text):
    raw_kw = [
        k.strip().lower()
        for k in (question.expected_keywords or "").split(",")
        if k.strip()
    ]
    norm_text = re.sub(r"\s+", " ", (response_text or "").lower())
    matched = [kw for kw in raw_kw if kw in norm_text]
    missing = [kw for kw in raw_kw if kw not in norm_text]
    if raw_kw:
        needed = max(1, math.ceil(len(raw_kw) * 0.5))
        passed = len(matched) >= needed
    else:
        passed = len(norm_text.strip()) >= 12
    return passed, matched, missing


@require_http_methods(["GET", "POST"])
def quiz(request, pk):
    lesson = accessible_lesson_or_404(request.user, pk)
    enrolled = is_enrolled_in_course(request.user, lesson.course)
    questions = list(lesson.questions.order_by("pk"))
    form = forms.Form(request.POST if request.method == "POST" else None)
    for q in questions:
        if q.question_type == Question.TYPE_STRUCTURED:
            form.fields[str(q.pk)] = forms.CharField(
                label=q.prompt,
                widget=forms.Textarea(
                    attrs={"rows": 3, "placeholder": "Write your structured response…"}
                ),
            )
        else:
            form.fields[str(q.pk)] = forms.ChoiceField(
                label=q.prompt, choices=q.options.items(), widget=forms.RadioSelect
            )

    if questions and form.is_valid():
        answers = []
        for q in questions:
            if q.question_type == Question.TYPE_STRUCTURED:
                response_text = form.cleaned_data[str(q.pk)].strip()
                passed, matched, missing = _evaluate_structured_answer(q, response_text)
                answers.append(
                    {
                        "type": "structured",
                        "objective": q.objective,
                        "prompt": q.prompt,
                        "selected": response_text,
                        "correct": q.model_answer,
                        "matched_keywords": matched,
                        "missing_keywords": missing,
                        "passed": passed,
                        "explanation": q.explanation,
                    }
                )
            else:
                selected = form.cleaned_data[str(q.pk)]
                answers.append(
                    {
                        "type": "mcq",
                        "objective": q.objective,
                        "prompt": q.prompt,
                        "selected": q.options[selected],
                        "correct": q.options[q.correct],
                        "passed": selected == q.correct,
                        "explanation": q.explanation,
                    }
                )
        score = sum(a["passed"] for a in answers)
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
            return redirect("result", pk=attempt.pk)
        return render(
            request,
            "learning/result.html",
            {"lesson": lesson, "answers": answers, "score": score, "following": next_study(request.user,lesson)},
        )
    return render(
        request,
        "learning/quiz.html",
        {"lesson": lesson, "form": form, "enrolled": enrolled},
    )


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
            "following": next_study(request.user,attempt.lesson),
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
    form = QuestionForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        q = form.save(commit=False)
        q.lesson = lesson
        q.save()
        messages.success(request, "Question added to lesson.")
        return redirect("faculty_lesson_questions", pk=lesson.pk)

    return render(
        request,
        "learning/faculty_questions.html",
        {
            "lesson": lesson,
            "questions": lesson.questions.order_by("pk"),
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
        request.POST if request.method == "POST" else None, instance=question
    )
    if form.is_valid():
        form.save()
        messages.success(
            request,
            "Question updated. Existing student grade snapshots are preserved.",
        )
        return redirect("faculty_lesson_questions", pk=question.lesson_id)
    return render(
        request,
        "learning/faculty_question_edit.html",
        {"question": question, "lesson": question.lesson, "form": form},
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
