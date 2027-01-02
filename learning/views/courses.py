"""Course, lesson, enrolment, and dedicated offline lesson views."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Prefetch, Q
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from ..forms import FacultyLessonForm
from ..anatomy import BY_SAMPLE
from ..atlas import resolve_bookmark
from ..models import Attempt, Course, CurriculumLink, Lesson, LessonProgress, PracticalStation
from ..roles import is_admin_user, is_faculty_user, safe_login_redirect_url
from ..services.access import (
    accessible_lesson_or_404,
    accessible_resources_qs,
    faculty_course_or_404,
    faculty_lesson_or_404,
    is_enrolled_in_course,
)


def accessible_lesson(user, pk):
    return accessible_lesson_or_404(user, pk)


@require_POST
@login_required
def enrol(request, pk):
    course = get_object_or_404(Course, pk=pk, open_enrolment=True)
    course.students.add(request.user)
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url:
        return redirect(safe_login_redirect_url(request, request.user, next_url))
    return redirect("courses")


@login_required
def courses(request):
    published = Prefetch("lessons", queryset=Lesson.objects.filter(published=True))
    teaching = (
        request.user.teaching.prefetch_related(published)
        if is_faculty_user(request.user)
        else []
    )
    return render(
        request,
        "learning/courses.html",
        {
            "runs": request.user.practice_runs.order_by("-pk")[:10],
            "courses": request.user.courses.prefetch_related(published),
            "teaching": teaching,
            "attempts": request.user.attempts.select_related("lesson")[:20],
        },
    )


def _lesson_resources_for(user, lesson_obj):
    topic_filter = (
        Q(course=lesson_obj.course, atlas_topic=lesson_obj.atlas_topic)
        if lesson_obj.atlas_topic
        else Q(pk__in=[])
    )
    return list(
        accessible_resources_qs(user)
        .filter(Q(lesson=lesson_obj) | topic_filter)
        .distinct()
        .order_by("-created")
    )


@require_http_methods(["GET", "POST"])
def lesson(request, pk):
    if (
        request.method == "GET"
        and request.GET.get("preview") == "1"
        and is_faculty_user(request.user)
    ):
        obj = faculty_lesson_or_404(request.user, pk)
    else:
        obj = accessible_lesson_or_404(request.user, pk)

    enrolled = is_enrolled_in_course(request.user, obj.course)
    study = BY_SAMPLE.get(obj.sample_key)
    has_questions = obj.questions.exists()
    progress = None
    if enrolled and obj.published:
        with transaction.atomic():
            progress, _ = LessonProgress.objects.get_or_create(
                student=request.user, lesson=obj
            )
            if request.method == "POST" and "mark_complete" in request.POST:
                done = request.POST.get("mark_complete") == "1"
                if (
                    done
                    and has_questions
                    and not Attempt.objects.filter(
                        student=request.user, lesson=obj
                    ).exists()
                ):
                    messages.warning(
                        request,
                        "Submit the lesson quiz before marking this lesson completed.",
                    )
                    return redirect("lesson", pk=obj.pk)
                now = timezone.now()
                progress.completed = done
                progress.completed_at = now if done else None
                progress.client_updated_at = now
                progress.save(
                    update_fields=[
                        "completed",
                        "completed_at",
                        "client_updated_at",
                        "last_viewed",
                    ]
                )
                messages.success(
                    request,
                    "Lesson marked as completed."
                    if done
                    else "Lesson marked as in progress.",
                )
                return redirect("lesson", pk=obj.pk)
            progress.save(update_fields=["last_viewed"])

    return render(
        request,
        "learning/lesson.html",
        {
            "lesson": obj,
            "enrolled": enrolled,
            "has_questions": has_questions,
            "has_assignment": (
                enrolled and obj.published and obj.course.instructor_id != request.user.pk
                and obj.rubrics.filter(Q(active=True) | Q(submissions__student=request.user)).exists()
            ),
            "has_stations": (
                enrolled and obj.published and obj.course.instructor_id != request.user.pk
                and obj.practical_stations.filter(
                    Q(status=PracticalStation.STATUS_PUBLISHED, published_version__isnull=False)
                    | Q(attempts__student=request.user)
                ).exists()
            ),
            "study": study,
            "study_views": [resolve_bookmark(key) for key in study.unit.models] if study else [],
            "study_reviewed": study and CurriculumLink.objects.filter(
                lesson=obj, unit=study.unit_key, status=CurriculumLink.Status.REVIEWED
            ).exists(),
            "progress": progress,
            "resources": _lesson_resources_for(request.user, obj),
        },
    )


def lesson_offline_content(request, pk):
    """Dedicated clean lesson content view for offline caching (no personal dashboard/account data)."""
    obj = accessible_lesson_or_404(request.user, pk)
    resources = _lesson_resources_for(request.user, obj)
    resp = render(
        request,
        "learning/lesson_offline.html",
        {
            "lesson": obj,
            "resources": resources,
            "study": BY_SAMPLE.get(obj.sample_key),
        },
    )
    resp["Cache-Control"] = "private, no-store"
    return resp


@login_required
@require_http_methods(["GET", "POST"])
def faculty_lesson_create(request, course_pk=None):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    initial = {}
    if course_pk is not None:
        course = faculty_course_or_404(request.user, course_pk)
        initial["course"] = course
    elif (
        not Course.objects.filter(instructor=request.user).exists()
        and not is_admin_user(request.user)
    ):
        messages.warning(
            request,
            "An administrator must assign a course to you before you can create lessons.",
        )
        return redirect("faculty_dashboard")

    form = FacultyLessonForm(
        request.POST if request.method == "POST" else None,
        initial=initial,
        user=request.user,
    )
    if form.is_valid():
        obj = form.save(commit=False)
        if not is_admin_user(request.user) and obj.course.instructor_id != request.user.pk:
            raise Http404
        obj.public_sample = False
        obj.save()
        messages.success(request, f"Lesson '{obj.title}' created.")
        return redirect("faculty_lesson_questions", pk=obj.pk)

    return render(
        request,
        "learning/faculty_lesson_form.html",
        {"form": form, "mode": "create"},
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_lesson_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    obj = faculty_lesson_or_404(request.user, pk)
    form = FacultyLessonForm(
        request.POST if request.method == "POST" else None,
        instance=obj,
        user=request.user,
        lock_course=True,
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.course = obj.course
        updated.public_sample = obj.public_sample
        updated.save()
        messages.success(request, f"Saved changes to '{updated.title}'.")
        return redirect("faculty_dashboard")

    return render(
        request,
        "learning/faculty_lesson_form.html",
        {"form": form, "lesson": obj, "mode": "edit"},
    )
