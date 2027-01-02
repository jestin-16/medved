"""Role dashboards, analytics, and administrator governance views."""

from collections import Counter

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Prefetch, Q
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from ..assistant import student_recommendations
from ..atlas import resolve_bookmark
from ..forms import AdminCourseCreateForm
from ..models import (
    Attempt,
    Course,
    CourseResource,
    FacultyApplication,
    Lesson,
    PracticeRun,
    RoleAuditEntry,
    Simulation,
)
from ..roles import (
    FACULTY_GROUP_NAME,
    approve_faculty_application,
    dashboard_url_for,
    decline_faculty_application,
    is_admin_user,
    is_faculty_user,
    last_active_admin_guard,
    revoke_faculty_access,
)
from ..curriculum import PERIODS
from ..services.stations import get_student_station_dashboard_summary
from ..services.analytics import compute_faculty_analytics
from ..services.revision import due_revision_cards_qs
from ..services.scoring import validate_and_score_simulation
from ..services.stations import faculty_pending_station_reviews_qs
from django.utils import timezone

User = get_user_model()


@login_required
def dashboard(request):
    return redirect(dashboard_url_for(request.user))


@login_required
def student_dashboard(request):
    published_lessons = Lesson.objects.filter(published=True).order_by("pk")
    enrolled_courses = list(
        request.user.courses.select_related("instructor", "instructor__profile")
        .prefetch_related(
            Prefetch("lessons", queryset=published_lessons),
            "lessons__questions",
        )
        .order_by("title")
    )
    progress_map = {
        p.lesson_id: p
        for p in request.user.lesson_progress.select_related("lesson", "lesson__course")
    }

    course_cards = []
    continue_candidates = []
    for course in enrolled_courses:
        lessons = list(course.lessons.all())
        completed_count = 0
        lesson_rows = []
        for l in lessons:
            prog = progress_map.get(l.pk)
            is_done = bool(prog and prog.completed)
            if is_done:
                completed_count += 1
            else:
                continue_candidates.append(
                    (prog.last_viewed if prog else None, l, course)
                )
            lesson_rows.append(
                {
                    "lesson": l,
                    "progress": prog,
                    "completed": is_done,
                    "viewed": bool(prog),
                    "has_quiz": bool(l.questions.all()),
                }
            )
        total = len(lessons)
        pct = min(100, round((completed_count / total) * 100)) if total else 0
        course_cards.append(
            {
                "course": course,
                "lessons": lesson_rows,
                "total": total,
                "completed": completed_count,
                "percent": pct,
            }
        )

    continue_item = None
    if continue_candidates:
        viewed = [c for c in continue_candidates if c[0] is not None]
        if viewed:
            viewed.sort(key=lambda c: c[0], reverse=True)
            _, next_lesson, next_course = viewed[0]
        else:
            _, next_lesson, next_course = continue_candidates[0]
        continue_item = {
            "lesson": next_lesson,
            "course": next_course,
            "completed_all": False,
        }
    elif course_cards:
        all_enrolled_lessons = [
            (progress_map.get(row["lesson"].pk), row["lesson"], card["course"])
            for card in course_cards
            for row in card["lessons"]
        ]
        if all_enrolled_lessons:
            all_enrolled_lessons.sort(
                key=lambda item: (item[0].last_viewed.timestamp() if item[0] else 0),
                reverse=True,
            )
            _, last_lesson, last_course = all_enrolled_lessons[0]
            continue_item = {
                "lesson": last_lesson,
                "course": last_course,
                "completed_all": True,
            }

    all_attempts = list(
        request.user.attempts.select_related("lesson", "lesson__course")
    )
    attempts = all_attempts[:20]

    latest_by_lesson = {}
    for attempt in all_attempts:
        latest_by_lesson.setdefault(attempt.lesson_id, attempt)

    objectives_to_review = []
    for attempt in latest_by_lesson.values():
        for ans in attempt.answers:
            if not ans.get("passed"):
                objectives_to_review.append(
                    {
                        "objective": ans["objective"],
                        "lesson": attempt.lesson,
                        "chosen": ans.get("selected", ""),
                        "correct": ans.get("correct", ""),
                    }
                )

    open_courses = list(
        Course.objects.filter(open_enrolment=True)
        .exclude(students=request.user)
        .annotate(
            published_count=Count("lessons", filter=Q(lessons__published=True))
        )
        .order_by("title")
    )
    saved_models = [
        resolve_bookmark(key)
        for key in request.user.bookmarks.order_by("pk").values_list("key", flat=True)
    ]

    sim_attempts = list(
        request.user.simulation_attempts.select_related("simulation").exclude(
            is_abandoned=True
        )[:10]
    )

    now = timezone.now()
    due_qs = due_revision_cards_qs(request.user, now=now)
    due_revision_count = due_qs.count()
    due_cards = list(due_qs[:5]) if due_revision_count else []
    station_summary = get_student_station_dashboard_summary(request.user, limit=5, now=now)

    return render(
        request,
        "learning/dashboard_student.html",
        {
            "course_cards": course_cards,
            "continue_item": continue_item,
            "study_period": PERIODS.get(getattr(getattr(request.user, "profile", None), "study_period", "")),
            "open_courses": open_courses,
            "attempts": attempts,
            "objectives_to_review": objectives_to_review[:10],
            "runs": request.user.practice_runs.order_by("-pk")[:10],
            "sim_attempts": sim_attempts,
            "recommendations": student_recommendations(request.user),
            "saved_models": saved_models,
            "due_revision_cards": due_cards,
            "due_revision_count": due_revision_count,
            "station_summary": station_summary,
            "competency_bookmark_count": request.user.competency_bookmarks.count(),
            "latest_application": request.user.faculty_applications.first(),
        },
    )


@login_required
@require_POST
def student_bookmark_remove(request):
    key = request.POST.get("key", "")
    request.user.bookmarks.filter(key=key).delete()
    return redirect("student_dashboard")


@login_required
def faculty_dashboard(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")

    assigned_courses = list(
        Course.objects.filter(instructor=request.user)
        .prefetch_related(
            Prefetch("lessons", queryset=Lesson.objects.order_by("pk")),
            "lessons__questions",
            "students",
        )
        .order_by("title")
    )
    lesson_ids = [
        l.pk for course in assigned_courses for l in course.lessons.all()
    ]
    all_attempts = (
        list(
            Attempt.objects.filter(lesson_id__in=lesson_ids)
            .select_related("student", "lesson", "lesson__course")
            .order_by("pk")
        )
        if lesson_ids
        else []
    )

    seen_pairs = set()
    missed_counter = Counter()
    missed_lesson_map = {}
    student_attempt_counts = Counter()
    annotated_submissions = []
    for attempt in all_attempts:
        pair = (attempt.lesson_id, attempt.student_id)
        student_attempt_counts[pair] += 1
        num = student_attempt_counts[pair]
        if pair not in seen_pairs:
            seen_pairs.add(pair)
            for ans in attempt.answers:
                if not ans.get("passed"):
                    key = (attempt.lesson_id, ans["objective"])
                    missed_counter[key] += 1
                    missed_lesson_map[key] = attempt.lesson
        annotated_submissions.append({"attempt": attempt, "number": num})

    annotated_submissions.reverse()
    frequently_missed = [
        {
            "lesson": missed_lesson_map[key],
            "objective": key[1],
            "count": count,
        }
        for key, count in missed_counter.most_common(10)
    ]

    course_cards = []
    total_students = set()
    published_count = 0
    draft_count = 0
    lesson_attempt_counts = Counter(a.lesson_id for a in all_attempts)
    for course in assigned_courses:
        students_list = list(course.students.all())
        total_students.update(s.pk for s in students_list)
        lessons_info = []
        for l in course.lessons.all():
            if l.published:
                published_count += 1
            else:
                draft_count += 1
            lessons_info.append(
                {
                    "lesson": l,
                    "question_count": len(l.questions.all()),
                    "attempt_count": lesson_attempt_counts[l.pk],
                }
            )
        course_cards.append(
            {
                "course": course,
                "student_count": len(students_list),
                "lessons": lessons_info,
            }
        )

    sim_qs = (
        Simulation.objects.filter(course__in=assigned_courses)
        .select_related("course", "archived_by")
        .prefetch_related("steps__choices__next_step")
        .annotate(attempt_count=Count("attempts"))
        .order_by("course__title", "title")
    )
    active_sims = []
    archived_sims = []
    for sim in sim_qs:
        steps = list(sim.steps.all())
        validation = validate_and_score_simulation(sim, steps=steps)
        row = {
            "sim": sim,
            "step_count": validation.step_count,
            "choice_count": validation.choice_count,
            "max_score": validation.max_score,
            "is_valid": validation.valid,
            "error_count": len(validation.errors),
            "attempt_count": sim.attempt_count,
        }
        if sim.is_archived:
            archived_sims.append(row)
        else:
            active_sims.append(row)

    resource_count = CourseResource.objects.filter(course__in=assigned_courses).count()
    pending_reviews_qs = faculty_pending_station_reviews_qs(request.user)
    pending_station_review_count = pending_reviews_qs.count()
    pending_station_reviews = (
        list(pending_reviews_qs[:5]) if pending_station_review_count else []
    )

    return render(
        request,
        "learning/dashboard_faculty.html",
        {
            "course_cards": course_cards,
            "assigned_sims": active_sims,
            "archived_sims": archived_sims,
            "resource_count": resource_count,
            "pending_station_review_count": pending_station_review_count,
            "pending_station_reviews": pending_station_reviews,
            "stats": {
                "courses": len(assigned_courses),
                "students": len(total_students),
                "published": published_count,
                "drafts": draft_count,
                "submissions": len(all_attempts),
                "pending_station_reviews": pending_station_review_count,
            },
            "frequently_missed": frequently_missed,
            "recent_submissions": annotated_submissions[:15],
        },
    )


@login_required
def faculty_analytics(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    return render(
        request,
        "learning/faculty_analytics.html",
        compute_faculty_analytics(request.user),
    )


@login_required
def admin_dashboard(request):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")

    pending_apps = list(
        FacultyApplication.objects.filter(status=FacultyApplication.STATUS_PENDING)
        .select_related("applicant", "applicant__profile")
        .order_by("created")
    )
    recent_apps = list(
        FacultyApplication.objects.exclude(status=FacultyApplication.STATUS_PENDING)
        .select_related("applicant", "reviewed_by")
        .order_by("-reviewed_at", "-pk")[:15]
    )

    uq = request.GET.get("uq", "").strip()
    users_qs = (
        User.objects.select_related("profile")
        .prefetch_related("groups")
        .order_by("username")
    )
    if uq:
        users_qs = users_qs.filter(
            Q(username__icontains=uq)
            | Q(email__icontains=uq)
            | Q(profile__full_name__icontains=uq)
        )
    users = list(users_qs[:40])

    cq = request.GET.get("cq", "").strip()
    courses_qs = (
        Course.objects.select_related("instructor")
        .prefetch_related(
            Prefetch("lessons", queryset=Lesson.objects.order_by("pk")),
            "students",
        )
        .order_by("title")
    )
    if cq:
        courses_qs = courses_qs.filter(
            Q(title__icontains=cq) | Q(instructor__username__icontains=cq)
        )
    courses_list = list(courses_qs[:30])

    assignable_instructors = list(
        User.objects.filter(is_active=True)
        .filter(
            Q(is_superuser=True)
            | Q(is_staff=True, groups__name=FACULTY_GROUP_NAME)
        )
        .distinct()
        .order_by("username")
    )
    active_faculty = list(
        User.objects.filter(
            is_active=True,
            is_staff=True,
            groups__name=FACULTY_GROUP_NAME,
            is_superuser=False,
        )
        .select_related("profile")
        .distinct()
        .order_by("username")
    )

    aggregate = {
        "total_users": User.objects.count(),
        "active_users": User.objects.filter(is_active=True).count(),
        "active_faculty": len(active_faculty),
        "pending_apps": len(pending_apps),
        "courses": Course.objects.count(),
        "published_lessons": Lesson.objects.filter(published=True).count(),
        "total_enrolments": Course.students.through.objects.count(),
        "total_attempts": Attempt.objects.count(),
        "total_practice": PracticeRun.objects.count(),
    }

    return render(
        request,
        "learning/dashboard_admin.html",
        {
            "pending_apps": pending_apps,
            "recent_apps": recent_apps,
            "active_faculty": active_faculty,
            "assignable_instructors": assignable_instructors,
            "users": users,
            "courses_list": courses_list,
            "course_form": AdminCourseCreateForm(),
            "audit_entries": RoleAuditEntry.objects.select_related("target", "actor")[:20],
            "aggregate": aggregate,
            "uq": uq,
            "cq": cq,
        },
    )


@login_required
@require_POST
def admin_application_decide(request, pk):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    app = get_object_or_404(FacultyApplication, pk=pk)
    decision = request.POST.get("decision")
    note = request.POST.get("decision_note", "")
    if decision == "approve":
        if approve_faculty_application(app, request.user, note):
            messages.success(
                request, f"Approved faculty access for {app.applicant.username}."
            )
        else:
            messages.info(request, "This application was already processed.")
    elif decision == "decline":
        if decline_faculty_application(app, request.user, note):
            messages.info(
                request, f"Declined faculty application for {app.applicant.username}."
            )
        else:
            messages.info(request, "This application was already processed.")
    return redirect("admin_dashboard")


@login_required
@require_POST
def admin_faculty_revoke(request, user_pk):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    target = get_object_or_404(User, pk=user_pk)
    ok, msg = revoke_faculty_access(
        target, request.user, request.POST.get("note", "")
    )
    (messages.success if ok else messages.warning)(request, msg)
    return redirect("admin_dashboard")


@login_required
@require_POST
def admin_user_update(request, user_pk):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    target = get_object_or_404(User, pk=user_pk)
    action = request.POST.get("action")
    if action == "toggle_active":
        will_active = not target.is_active
        err = last_active_admin_guard(target, will_active, target.is_superuser)
        if err:
            messages.error(request, err)
            return redirect("admin_dashboard")
        target.is_active = will_active
        target.save(update_fields=["is_active"])
        RoleAuditEntry.objects.create(
            target=target,
            actor=request.user,
            action="user_activated" if will_active else "user_deactivated",
            note="Updated from administrator dashboard",
        )
        messages.success(
            request,
            f"Account '{target.username}' is now {'active' if will_active else 'inactive'}.",
        )
    elif action == "toggle_admin":
        will_super = not target.is_superuser
        err = last_active_admin_guard(target, target.is_active, will_super)
        if err:
            messages.error(request, err)
            return redirect("admin_dashboard")
        target.is_superuser = will_super
        if will_super:
            target.is_staff = True
        target.save(update_fields=["is_superuser", "is_staff"])
        RoleAuditEntry.objects.create(
            target=target,
            actor=request.user,
            action="admin_granted" if will_super else "admin_revoked",
            note="Updated from administrator dashboard",
        )
        messages.success(
            request,
            f"Administrator status {'granted to' if will_super else 'removed from'} {target.username}.",
        )
    return redirect("admin_dashboard")


@login_required
@require_POST
def admin_course_create(request):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    form = AdminCourseCreateForm(request.POST)
    if form.is_valid():
        course = form.save()
        messages.success(request, f"Course '{course.title}' created.")
    else:
        messages.error(request, "Could not create course. Check title and instructor.")
    return redirect("admin_dashboard")


@login_required
@require_POST
def admin_course_update(request, pk):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    course = get_object_or_404(Course, pk=pk)
    instructor_id = request.POST.get("instructor")
    open_enrolment = request.POST.get("open_enrolment") == "1"
    if instructor_id:
        instructor = get_object_or_404(
            User.objects.filter(is_active=True).filter(
                Q(is_superuser=True)
                | Q(is_staff=True, groups__name=FACULTY_GROUP_NAME)
            ),
            pk=instructor_id,
        )
        course.instructor = instructor
    course.open_enrolment = open_enrolment
    course.save()
    messages.success(request, f"Updated settings for '{course.title}'.")
    return redirect("admin_dashboard")


@login_required
@require_http_methods(["GET", "POST"])
def admin_course_roster(request, pk):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    course = get_object_or_404(Course.objects.select_related("instructor"), pk=pk)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add":
            username = request.POST.get("username", "").strip()
            student = User.objects.filter(username=username, is_active=True).first()
            if not student:
                messages.error(
                    request, f"No active user found with username '{username}'."
                )
            else:
                course.students.add(student)
                messages.success(request, f"Added {student.username} to {course.title}.")
        elif action == "remove":
            student_id = request.POST.get("student_id")
            student = get_object_or_404(User, pk=student_id)
            course.students.remove(student)
            messages.info(request, f"Removed {student.username} from {course.title}.")
        return redirect("admin_course_roster", pk=course.pk)

    enrolled_ids = set(course.students.values_list("pk", flat=True))
    candidates = (
        User.objects.filter(is_active=True)
        .exclude(pk__in=enrolled_ids)
        .order_by("username")[:50]
    )
    return render(
        request,
        "learning/admin_roster.html",
        {
            "course": course,
            "students": course.students.select_related("profile").order_by("username"),
            "candidates": candidates,
        },
    )


@login_required
@require_POST
def admin_lesson_sample_toggle(request, pk):
    if not is_admin_user(request.user):
        return HttpResponseForbidden("Administrator access required.")
    lesson = get_object_or_404(Lesson, pk=pk)
    lesson.public_sample = not lesson.public_sample
    lesson.save(update_fields=["public_sample"])
    messages.success(
        request,
        f"'{lesson.title}' public sample status set to {'enabled' if lesson.public_sample else 'disabled'}.",
    )
    return redirect("admin_dashboard")
