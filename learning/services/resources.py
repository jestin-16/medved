"""Validation and safe upload handling for course resources."""

from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError

from ..models import Course, CourseResource, Lesson

ALLOWED_RESOURCE_EXTENSIONS = {
    ".pdf",
    ".txt",
    ".md",
    ".csv",
    ".doc",
    ".docx",
    ".ppt",
    ".pptx",
    ".xls",
    ".xlsx",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
}

INLINE_SAFE_EXTENSIONS = {".pdf", ".txt", ".png", ".jpg", ".jpeg", ".webp"}

DEFAULT_MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # 10 MB


def max_resource_upload_bytes():
    return int(getattr(settings, "MAX_RESOURCE_UPLOAD_BYTES", DEFAULT_MAX_UPLOAD_BYTES))


def validate_resource_file(uploaded_file):
    """Validate uploaded resource extension and file size."""
    if not uploaded_file:
        return uploaded_file
    ext = Path(uploaded_file.name or "").suffix.lower()
    if ext not in ALLOWED_RESOURCE_EXTENSIONS:
        allowed_list = ", ".join(sorted(ALLOWED_RESOURCE_EXTENSIONS))
        raise ValidationError(
            f"Unsupported file type '{ext or 'unknown'}'. Allowed formats: {allowed_list}."
        )
    limit = max_resource_upload_bytes()
    if uploaded_file.size > limit:
        limit_mb = limit / (1024 * 1024)
        raise ValidationError(
            f"File size exceeds the {limit_mb:.0f} MB upload limit."
        )
    return uploaded_file


def validate_resource_relations(course, lesson, visibility):
    """Validate course/lesson consistency and visibility rules.

    Returns dict of field_name -> error_message.
    """
    errors = {}
    if lesson is not None:
        if course is None:
            errors["course"] = "Select a course for the chosen lesson."
        elif lesson.course_id != course.pk:
            errors["lesson"] = "Choose a lesson belonging to the selected course."
        elif visibility == CourseResource.VISIBILITY_PUBLIC and (
            not lesson.published or not lesson.public_sample
        ):
            errors["visibility"] = (
                "Only resources on published public-sample lessons (or course-level resources) can be marked public."
            )
    return errors


def permitted_courses_for_resources(user):
    if user and user.is_authenticated and user.is_superuser:
        return Course.objects.all().order_by("title")
    return Course.objects.filter(instructor=user).order_by("title")


def permitted_lessons_for_resources(user, course_id=None):
    qs = Lesson.objects.select_related("course")
    if not (user and user.is_authenticated and user.is_superuser):
        qs = qs.filter(course__instructor=user)
    if course_id:
        qs = qs.filter(course_id=course_id)
    return qs.order_by("course__title", "title")


def should_serve_as_attachment(filename):
    ext = Path(filename or "").suffix.lower()
    return ext not in INLINE_SAFE_EXTENSIONS
