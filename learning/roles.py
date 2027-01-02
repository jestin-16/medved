"""Role, permission, and faculty workflow helpers."""

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.db import transaction
from django.urls import Resolver404, resolve, reverse
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme

from .models import (
    CourseResource,
    FacultyApplication,
    Lesson,
    PracticalStation,
    Question,
    RoleAuditEntry,
    Simulation,
    SimulationChoice,
    SimulationStep,
    StationAttempt,
    UserProfile,
)

FACULTY_GROUP_NAME = "Faculty"
FACULTY_PERMISSION_CODENAMES = [
    "add_lesson",
    "change_lesson",
    "view_lesson",
    "add_question",
    "change_question",
    "view_question",
    "delete_question",
]


def ensure_faculty_group():
    """Create or update the Faculty group and its lesson/question permissions."""
    group, _ = Group.objects.get_or_create(name=FACULTY_GROUP_NAME)
    perms = list(
        Permission.objects.filter(
            content_type__app_label="learning",
            codename__in=FACULTY_PERMISSION_CODENAMES,
        )
    )
    if perms:
        group.permissions.add(*perms)
    return group


def ensure_profile(user):
    """Return or create the UserProfile for a user."""
    profile, _ = UserProfile.objects.get_or_create(
        user=user,
        defaults={
            "full_name": user.get_full_name().strip(),
        },
    )
    return profile


def display_name(user):
    """Return the user's preferred display name."""
    if not user or not user.is_authenticated:
        return ""
    profile = getattr(user, "profile", None)
    if profile and profile.full_name:
        return profile.full_name
    full = user.get_full_name().strip()
    return full or user.username


def is_admin_user(user):
    return bool(user and user.is_authenticated and user.is_active and user.is_superuser)


def is_faculty_user(user):
    return bool(
        user
        and user.is_authenticated
        and user.is_active
        and (
            user.is_superuser
            or (
                user.is_staff
                and user.groups.filter(name=FACULTY_GROUP_NAME).exists()
            )
        )
    )


def user_role_label(user):
    if is_admin_user(user):
        return "Administrator"
    if is_faculty_user(user):
        return "Faculty"
    latest = user.faculty_applications.first() if user.is_authenticated else None
    if latest and latest.status == FacultyApplication.STATUS_PENDING:
        return "Student (Faculty pending)"
    return "Student"


def dashboard_url_for(user):
    if is_admin_user(user):
        return reverse("admin_dashboard")
    if is_faculty_user(user):
        return reverse("faculty_dashboard")
    return reverse("student_dashboard")


def user_can_access_next(user, next_url):
    """Check whether the authenticated user has permission to land on a local next URL."""
    if not next_url:
        return False
    path = next_url.split("?", 1)[0]
    if path.startswith("/admin/"):
        return bool(user.is_authenticated and user.is_active and user.is_staff)
    try:
        match = resolve(path)
    except Resolver404:
        return False
    name = match.url_name
    if name in {"station_start", "station_finish"}:
        return False
    if name in {
        "admin_dashboard",
        "admin_application_decide",
        "admin_faculty_revoke",
        "admin_user_update",
        "admin_course_create",
        "admin_course_update",
        "admin_course_roster",
        "admin_lesson_sample_toggle",
    }:
        return is_admin_user(user)
    if name in {
        "faculty_dashboard",
        "curriculum_coverage",
        "faculty_lesson_create",
        "faculty_course_lesson_create",
        "faculty_lesson_edit",
        "faculty_lesson_questions",
        "faculty_lesson_rubric",
        "faculty_lesson_review",
        "faculty_lesson_stations",
        "faculty_station_reviews_queue",
        "faculty_station_edit",
        "faculty_station_preview",
        "faculty_station_review",
        "faculty_question_edit",
        "faculty_question_delete",
        "faculty_resources",
        "faculty_resource_edit",
        "faculty_resource_delete",
        "faculty_simulation_create",
        "faculty_simulation_edit",
        "faculty_simulation_delete",
        "faculty_simulation_archive",
        "faculty_simulation_restore",
        "faculty_simulation_step_edit",
        "faculty_simulation_step_delete",
        "faculty_simulation_choice_edit",
        "faculty_simulation_choice_delete",
        "faculty_analytics",
    }:
        if not is_faculty_user(user):
            return False
        if name == "faculty_station_review":
            pk = match.kwargs.get("pk")
            station_id = match.kwargs.get("station_id")
            attempt_id = match.kwargs.get("attempt_id")
            qs = StationAttempt.objects.filter(
                pk=attempt_id,
                station_id=station_id,
                station__lesson_id=pk,
            ).exclude(student=user)
            if not is_admin_user(user):
                qs = qs.filter(station__lesson__course__instructor=user)
            return qs.exists()
        if "pk" in match.kwargs and not is_admin_user(user):
            pk = match.kwargs["pk"]
            if name in {"faculty_station_edit", "faculty_station_preview"}:
                return PracticalStation.objects.filter(
                    pk=match.kwargs.get("station_id"),
                    lesson_id=pk,
                    lesson__course__instructor=user,
                ).exists()
            if name in {
                "faculty_lesson_edit",
                "faculty_lesson_questions",
                "faculty_lesson_rubric",
                "faculty_lesson_review",
                "faculty_lesson_stations",
            }:
                return Lesson.objects.filter(pk=pk, course__instructor=user).exists()
            if name in {"faculty_question_edit", "faculty_question_delete"}:
                return Question.objects.filter(
                    pk=pk, lesson__course__instructor=user
                ).exists()
            if name in {"faculty_resource_edit", "faculty_resource_delete"}:
                return CourseResource.objects.filter(
                    pk=pk, course__instructor=user
                ).exists()
            if name in {
                "faculty_simulation_edit",
                "faculty_simulation_delete",
                "faculty_simulation_archive",
                "faculty_simulation_restore",
            }:
                return Simulation.objects.filter(
                    pk=pk, course__instructor=user
                ).exists()
            if name in {
                "faculty_simulation_step_edit",
                "faculty_simulation_step_delete",
            }:
                return SimulationStep.objects.filter(
                    pk=pk, simulation__course__instructor=user
                ).exists()
            if name in {
                "faculty_simulation_choice_edit",
                "faculty_simulation_choice_delete",
            }:
                return SimulationChoice.objects.filter(
                    pk=pk, step__simulation__course__instructor=user
                ).exists()
        return True
    if name == "lesson_stations":
        from .services.access import student_station_lessons_qs

        return student_station_lessons_qs(user).filter(pk=match.kwargs.get("pk")).exists()
    if name in {"station_attempt", "station_self_assess", "station_result"}:
        from .services.access import student_station_attempts_qs

        return student_station_attempts_qs(user).filter(
            pk=match.kwargs.get("attempt_id")
        ).exists()
    if name == "report":
        if not is_faculty_user(user):
            return False
        return Lesson.objects.filter(
            pk=match.kwargs.get("pk"), course__instructor=user
        ).exists() or is_admin_user(user)
    return True


def safe_login_redirect_url(request, user, candidate):
    """Validate a local next URL and enforce role permission before redirecting."""
    if candidate and url_has_allowed_host_and_scheme(
        candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        if candidate.startswith("/") and user_can_access_next(user, candidate):
            return candidate
    return reverse("dashboard")


@transaction.atomic
def approve_faculty_application(application, reviewer, note=""):
    """Approve a pending faculty application safely and idempotently."""
    locked = FacultyApplication.objects.select_for_update().get(pk=application.pk)
    if locked.status != FacultyApplication.STATUS_PENDING:
        return False
    faculty_group = ensure_faculty_group()
    applicant = locked.applicant
    profile = ensure_profile(applicant)
    profile.institution = locked.institution
    profile.department = locked.department
    profile.save(update_fields=["institution", "department", "updated"])

    applicant.is_staff = True
    applicant.save(update_fields=["is_staff"])
    applicant.groups.add(faculty_group)

    locked.status = FacultyApplication.STATUS_APPROVED
    locked.reviewed_by = reviewer
    locked.reviewed_at = timezone.now()
    locked.decision_note = note.strip()
    locked.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note"]
    )
    RoleAuditEntry.objects.create(
        target=applicant,
        actor=reviewer,
        action="approved",
        note=f"{locked.institution} / {locked.department}"
        + (f" — {note.strip()}" if note.strip() else ""),
    )
    return True


@transaction.atomic
def decline_faculty_application(application, reviewer, note=""):
    """Decline a pending faculty application safely."""
    locked = FacultyApplication.objects.select_for_update().get(pk=application.pk)
    if locked.status != FacultyApplication.STATUS_PENDING:
        return False
    locked.status = FacultyApplication.STATUS_DECLINED
    locked.reviewed_by = reviewer
    locked.reviewed_at = timezone.now()
    locked.decision_note = note.strip()
    locked.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note"]
    )
    RoleAuditEntry.objects.create(
        target=locked.applicant,
        actor=reviewer,
        action="declined",
        note=note.strip() or f"{locked.institution} / {locked.department}",
    )
    return True


@transaction.atomic
def revoke_faculty_access(target_user, reviewer, note=""):
    """Revoke teaching privileges without deleting or altering student history."""
    if target_user.is_superuser:
        return False, "Superuser accounts cannot be revoked as faculty here."
    faculty_group = Group.objects.filter(name=FACULTY_GROUP_NAME).first()
    had_access = target_user.is_staff or (
        faculty_group is not None
        and target_user.groups.filter(pk=faculty_group.pk).exists()
    )
    if faculty_group is not None:
        target_user.groups.remove(faculty_group)
    if target_user.is_staff:
        target_user.is_staff = False
        target_user.save(update_fields=["is_staff"])

    latest_approved = FacultyApplication.objects.filter(
        applicant=target_user, status=FacultyApplication.STATUS_APPROVED
    ).first()
    if latest_approved:
        latest_approved.status = FacultyApplication.STATUS_REVOKED
        latest_approved.reviewed_by = reviewer
        latest_approved.reviewed_at = timezone.now()
        if note.strip():
            latest_approved.decision_note = note.strip()
        latest_approved.save(
            update_fields=["status", "reviewed_by", "reviewed_at", "decision_note"]
        )

    if had_access or latest_approved:
        RoleAuditEntry.objects.create(
            target=target_user,
            actor=reviewer,
            action="revoked",
            note=note.strip() or "Teaching access revoked",
        )
        return True, "Teaching access revoked."
    return False, "User does not currently hold teaching access."


def last_active_admin_guard(target_user, will_be_active, will_be_superuser):
    """Return an error string if the change would lock out the last active superuser."""
    if not target_user.is_superuser:
        return None
    if will_be_active and will_be_superuser:
        return None
    User = get_user_model()
    remaining = (
        User.objects.filter(is_active=True, is_superuser=True)
        .exclude(pk=target_user.pk)
        .exists()
    )
    if not remaining:
        return "Cannot deactivate or demote the last active administrator."
    return None
