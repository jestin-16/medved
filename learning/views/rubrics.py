"""Versioned written exercises with one explicit faculty review per submission."""

from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import F
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from ..models import Lesson, Rubric, RubricCriterion, RubricSubmission
from ..roles import is_faculty_user
from ..services.access import (
    accessible_lesson_or_404,
    faculty_lesson_or_404,
    is_enrolled_in_course,
)


class AssignmentForm(forms.Form):
    version = forms.IntegerField(widget=forms.HiddenInput)
    kind = forms.ChoiceField(choices=Rubric.Kind.choices, label="Exercise")
    prompt = forms.CharField(max_length=2000, widget=forms.Textarea(attrs={"rows": 4}))
    criteria = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 5}),
        help_text="Enter one criterion per line, up to ten. Each is worth four points.",
    )

    def clean_criteria(self):
        lines = [
            s.strip() for s in self.cleaned_data["criteria"].splitlines() if s.strip()
        ]
        if not 1 <= len(lines) <= 10 or any(len(line) > 200 for line in lines):
            raise forms.ValidationError(
                "Use 1–10 criteria of up to 200 characters each."
            )
        if len({line.casefold() for line in lines}) != len(lines):
            raise forms.ValidationError("Each criterion must be distinct.")
        return lines


class ResponseForm(forms.Form):
    version = forms.IntegerField(widget=forms.HiddenInput)
    response = forms.CharField(
        label="Your response",
        max_length=6000,
        widget=forms.Textarea(attrs={"rows": 9}),
    )


class ReviewForm(forms.Form):
    def __init__(self, criteria, data=None):
        super().__init__(data)
        for criterion in criteria:
            self.fields[f"mark_{criterion.pk}"] = forms.IntegerField(
                label=f"{criterion.description} (0–4)",
                min_value=0,
                max_value=4,
            )
        self.fields["feedback"] = forms.CharField(
            max_length=3000, widget=forms.Textarea(attrs={"rows": 5})
        )


def _faculty_lesson(user, pk):
    if not is_faculty_user(user):
        raise Http404
    return faculty_lesson_or_404(user, pk)


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
@transaction.atomic
def faculty_rubric(request, pk):
    lesson = _faculty_lesson(request.user, pk)
    if request.method == "POST":
        # Serialize publication and submission on the same parent, even for the first version.
        Lesson.objects.select_for_update().get(pk=pk)
    current = lesson.rubrics.filter(active=True).first()
    version = current.pk if current else 0
    initial = {"version": version}
    if current:
        initial.update(
            kind=current.kind,
            prompt=current.prompt,
            criteria="\n".join(current.criteria.values_list("description", flat=True)),
        )
    form = AssignmentForm(
        request.POST if request.method == "POST" else None, initial=initial
    )
    if request.method == "POST":
        if request.POST.get("version") != str(version):
            messages.warning(
                request, "The assignment changed. Review the latest version."
            )
            return redirect("faculty_lesson_rubric", pk=pk)
        if request.POST.get("action") == "close" and current:
            current.active = False
            current.save(update_fields=["active"])
            messages.success(
                request, "Closed to new responses. Existing work is still available."
            )
            return redirect("faculty_lesson_rubric", pk=pk)
        if form.is_valid():
            values = form.cleaned_data
            if current:
                current.active = False
                current.save(update_fields=["active"])
            rubric = lesson.rubrics.create(kind=values["kind"], prompt=values["prompt"])
            RubricCriterion.objects.bulk_create(
                [
                    RubricCriterion(rubric=rubric, description=text)
                    for text in values["criteria"]
                ]
            )
            messages.success(request, "Saved a new assignment version.")
            return redirect("faculty_lesson_rubric", pk=pk)
    submissions = (
        RubricSubmission.objects.filter(rubric__lesson=lesson)
        .select_related("student", "rubric")
        .order_by(F("reviewed_at").asc(nulls_first=True), "-submitted_at", "-pk")
    )
    return render(
        request,
        "learning/faculty_rubric.html",
        {
            "lesson": lesson,
            "current": current,
            "form": form,
            "page": Paginator(submissions, 25).get_page(request.GET.get("page")),
        },
    )


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
@transaction.atomic
def lesson_rubric(request, pk):
    lesson = accessible_lesson_or_404(request.user, pk)
    if lesson.course.instructor_id == request.user.pk or not is_enrolled_in_course(
        request.user, lesson.course
    ):
        raise Http404
    if request.method == "POST":
        get_object_or_404(Lesson.objects.select_for_update(), pk=pk, published=True)
    current = lesson.rubrics.filter(active=True).first()
    history = request.user.rubric_submissions.filter(
        rubric__lesson=lesson
    ).select_related("rubric")
    if request.method == "POST" and (
        not current or request.POST.get("version") != str(current.pk)
    ):
        messages.warning(
            request,
            "This assignment changed or closed. Your response was not submitted.",
        )
        return redirect("lesson_rubric", pk=pk)
    form = None
    if current and not history.filter(rubric=current).exists():
        form = ResponseForm(
            request.POST if request.method == "POST" else None,
            initial={"version": current.pk},
        )
        if form.is_valid():
            RubricSubmission.objects.get_or_create(
                student=request.user,
                rubric=current,
                defaults={"response": form.cleaned_data["response"]},
            )
            return redirect("lesson_rubric", pk=pk)
    return render(
        request,
        "learning/lesson_rubric.html",
        {
            "lesson": lesson,
            "current": current,
            "form": form,
            "history": history,
        },
    )


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def review_rubric(request, pk, submission_id):
    lesson = _faculty_lesson(request.user, pk)
    submission = get_object_or_404(
        RubricSubmission.objects.select_related("rubric", "student", "reviewer"),
        pk=submission_id,
        rubric__lesson=lesson,
    )
    if submission.student_id == request.user.pk:
        raise Http404
    form = None
    if not submission.reviewed_at:
        criteria = list(submission.rubric.criteria.all())
        form = ReviewForm(criteria, request.POST if request.method == "POST" else None)
        if form.is_valid() and criteria:
            marks = [
                {
                    "criterion": item.description,
                    "points": form.cleaned_data[f"mark_{item.pk}"],
                }
                for item in criteria
            ]
            # Only the first reviewer to submit can write a decision.
            saved = RubricSubmission.objects.filter(
                pk=submission.pk, reviewed_at=None
            ).update(
                marks=marks,
                feedback=form.cleaned_data["feedback"],
                reviewer=request.user,
                reviewed_at=timezone.now(),
            )
            if saved:
                messages.success(request, "Feedback sent to the learner.")
            else:
                messages.warning(request, "Another review has already been saved.")
            return redirect("faculty_lesson_review", pk=pk, submission_id=submission.pk)
    return render(
        request,
        "learning/review_rubric.html",
        {
            "lesson": lesson,
            "submission": submission,
            "form": form,
        },
    )
