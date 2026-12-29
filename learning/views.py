from collections import Counter

from django import forms
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .models import Attempt, Lesson


@login_required
def courses(request):
    published = Prefetch("lessons", queryset=Lesson.objects.filter(published=True))
    return render(
        request,
        "learning/courses.html",
        {
            "runs": request.user.practice_runs.order_by("-pk")[:10],
            "courses": request.user.courses.prefetch_related(published),
            "teaching": request.user.teaching.prefetch_related(published),
            "attempts": request.user.attempts.select_related("lesson")[:20],
        },
    )


def accessible_lesson(user, pk):
    allowed = Q(public_sample=True)
    if user.is_authenticated:
        allowed |= Q(course__students=user) | Q(course__instructor=user)
    return get_object_or_404(
        Lesson.objects.select_related("course")
        .filter(allowed, published=True)
        .distinct(),
        pk=pk,
    )


def lesson(request, pk):
    return render(
        request, "learning/lesson.html", {"lesson": accessible_lesson(request.user, pk)}
    )


@require_http_methods(["GET", "POST"])
def quiz(request, pk):
    lesson = accessible_lesson(request.user, pk)
    enrolled = (
        request.user.is_authenticated
        and lesson.course.students.filter(pk=request.user.pk).exists()
    )
    questions = list(lesson.questions.order_by("pk"))
    form = forms.Form(request.POST if request.method == "POST" else None)
    for q in questions:
        form.fields[str(q.pk)] = forms.ChoiceField(
            label=q.prompt, choices=q.options.items(), widget=forms.RadioSelect
        )

    if questions and form.is_valid():
        answers = []
        for q in questions:
            selected = form.cleaned_data[str(q.pk)]
            answers.append(
                {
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
            attempt = Attempt.objects.create(
                student=request.user, lesson=lesson, score=score, answers=answers
            )
            return redirect("result", pk=attempt.pk)
        return render(
            request,
            "learning/result.html",
            {"lesson": lesson, "answers": answers, "score": score},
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
        },
    )


@login_required
def report(request, pk):
    lesson = get_object_or_404(Lesson, pk=pk, course__instructor=request.user)
    seen = set()
    missed = Counter()
    for attempt in lesson.attempts.order_by("pk"):
        if attempt.student_id not in seen:
            seen.add(attempt.student_id)
            missed.update(a["objective"] for a in attempt.answers if not a["passed"])
    return render(
        request,
        "learning/report.html",
        {
            "lesson": lesson,
            "missed": missed.most_common(),
            "count": len(seen),
            "attempts": lesson.attempts.select_related("student"),
        },
    )
