"""Centralized access-control querysets and ownership helpers."""

from django.db.models import Q
from django.shortcuts import get_object_or_404

from ..models import (
    Course,
    CourseResource,
    Lesson,
    Question,
    Simulation,
    SimulationChoice,
    SimulationStep,
    StationAttempt,
)
from ..roles import is_admin_user, is_faculty_user


def accessible_lessons_qs(user):
    """Published lessons visible to the user (public samples, enrolled, or instructor)."""
    allowed = Q(published=True, public_sample=True)
    if user and user.is_authenticated:
        if is_admin_user(user):
            return Lesson.objects.select_related("course").filter(published=True)
        allowed |= Q(published=True, course__students=user) | Q(
            published=True, course__instructor=user
        )
    return Lesson.objects.select_related("course").filter(allowed).distinct()


def accessible_lesson_or_404(user, pk):
    return get_object_or_404(accessible_lessons_qs(user), pk=pk)


def accessible_resources_qs(user):
    """Consistent resource visibility across lessons, downloads, atlas API and AI RAG.

    Rules:
    - Admins: all resources.
    - Course instructor (approved faculty/owner): all resources in assigned courses.
    - Enrolled students: resources in their courses where the linked lesson is published (or unlinked).
    - Anonymous / non-enrolled users: only resources marked `visibility='public'` AND either
      unlinked from any lesson or linked to a published public-sample lesson.
    """
    public_filter = Q(visibility=CourseResource.VISIBILITY_PUBLIC) & (
        Q(lesson__isnull=True)
        | Q(lesson__published=True, lesson__public_sample=True)
    )
    if user and user.is_authenticated:
        if is_admin_user(user):
            return CourseResource.objects.select_related("course", "lesson").all()
        enrolled_filter = Q(course__students=user) & (
            Q(lesson__isnull=True) | Q(lesson__published=True)
        )
        instructor_filter = Q(course__instructor=user)
        allowed = public_filter | enrolled_filter | instructor_filter
    else:
        allowed = public_filter
    return (
        CourseResource.objects.select_related("course", "lesson")
        .filter(allowed)
        .distinct()
    )


def accessible_simulations_qs(user, *, include_archived=False):
    """Active published simulations visible to students/guests (and owned courses)."""
    qs = Simulation.objects.select_related("course")
    if not include_archived:
        qs = qs.filter(is_archived=False)
    allowed = Q(published=True, public_sample=True)
    if user and user.is_authenticated:
        if is_admin_user(user):
            return qs.filter(published=True)
        allowed |= Q(published=True, course__students=user) | Q(
            published=True, course__instructor=user
        )
    return qs.filter(allowed).distinct()


def is_enrolled_in_course(user, course):
    return bool(
        user
        and user.is_authenticated
        and course.students.filter(pk=user.pk).exists()
    )


def student_station_lessons_qs(user):
    """Published lessons where the user is an actively enrolled non-instructor learner."""
    if not user or not user.is_authenticated or not user.is_active:
        return Lesson.objects.none()
    return (
        Lesson.objects.select_related("course")
        .filter(published=True, course__students=user)
        .exclude(course__instructor=user)
        .distinct()
    )


def student_station_lesson_or_404(user, pk):
    return get_object_or_404(student_station_lessons_qs(user), pk=pk)


def student_station_attempts_qs(user):
    """Station attempts owned by the user on published lessons with active non-instructor enrolment."""
    if not user or not user.is_authenticated or not user.is_active:
        return StationAttempt.objects.none()
    return (
        StationAttempt.objects.select_related(
            "station", "station__lesson", "station__lesson__course", "version"
        )
        .filter(
            student=user,
            station__lesson__published=True,
            station__lesson__course__students=user,
        )
        .exclude(station__lesson__course__instructor=user)
        .distinct()
    )


def owned_station_attempt_or_404(user, attempt_id):
    return get_object_or_404(student_station_attempts_qs(user), pk=attempt_id)


def faculty_course_or_404(user, pk):
    qs = Course.objects.all()
    if not is_admin_user(user):
        qs = qs.filter(instructor=user)
    return get_object_or_404(qs, pk=pk)


def faculty_lesson_or_404(user, pk):
    qs = Lesson.objects.select_related("course")
    if not is_admin_user(user):
        qs = qs.filter(course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def faculty_question_or_404(user, pk):
    qs = Question.objects.select_related("lesson", "lesson__course")
    if not is_admin_user(user):
        qs = qs.filter(lesson__course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def faculty_resource_or_404(user, pk):
    qs = CourseResource.objects.select_related("course", "lesson")
    if not is_admin_user(user):
        qs = qs.filter(course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def faculty_simulation_or_404(user, pk):
    qs = Simulation.objects.select_related("course", "archived_by")
    if not is_admin_user(user):
        qs = qs.filter(course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def faculty_step_or_404(user, pk):
    qs = SimulationStep.objects.select_related("simulation", "simulation__course")
    if not is_admin_user(user):
        qs = qs.filter(simulation__course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def faculty_choice_or_404(user, pk):
    qs = SimulationChoice.objects.select_related(
        "step", "step__simulation", "step__simulation__course"
    )
    if not is_admin_user(user):
        qs = qs.filter(step__simulation__course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def can_view_simulation_attempt(user, attempt):
    if not user or not user.is_authenticated:
        return False
    if attempt.student_id == user.pk:
        return True
    if is_faculty_user(user):
        return (
            is_admin_user(user)
            or attempt.simulation.course.instructor_id == user.pk
        )
    return False
