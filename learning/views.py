import math
import re
from collections import Counter

from django import forms
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Count, Prefetch, Q
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods, require_POST

from .assistant import student_recommendations
from .atlas import resolve_bookmark
from .forms import AdminCourseCreateForm, FacultyLessonForm, QuestionForm
from .models import (
    Attempt,
    Course,
    CourseResource,
    FacultyApplication,
    Lesson,
    LessonProgress,
    PracticeRun,
    Question,
    RoleAuditEntry,
    Simulation,
)
from .roles import (
    FACULTY_GROUP_NAME,
    approve_faculty_application,
    dashboard_url_for,
    decline_faculty_application,
    is_admin_user,
    is_faculty_user,
    last_active_admin_guard,
    revoke_faculty_access,
)

User = get_user_model()


def _faculty_course_or_404(user, pk):
    qs = Course.objects.all()
    if not is_admin_user(user):
        qs = qs.filter(instructor=user)
    return get_object_or_404(qs, pk=pk)


def _faculty_lesson_or_404(user, pk):
    qs = Lesson.objects.select_related("course")
    if not is_admin_user(user):
        qs = qs.filter(course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def _first_attempt_stats(attempts_qs):
    """Return (first_student_count, missed_counter, annotated_attempts)."""
    seen = {}
    missed = Counter()
    ordered = list(attempts_qs.select_related("student", "lesson").order_by("pk"))
    counts = Counter()
    annotated = []
    for attempt in ordered:
        counts[attempt.student_id] += 1
        attempt_num = counts[attempt.student_id]
        if attempt.student_id not in seen:
            seen[attempt.student_id] = attempt
            missed.update(a["objective"] for a in attempt.answers if not a.get("passed"))
        annotated.append({"attempt": attempt, "number": attempt_num})
    annotated.reverse()
    return len(seen), missed, annotated


@login_required
def dashboard(request):
    return redirect(dashboard_url_for(request.user))


@login_required
def student_dashboard(request):
    published_lessons = Lesson.objects.filter(published=True).order_by("pk")
    enrolled_courses = list(
        request.user.courses.prefetch_related(
            Prefetch("lessons", queryset=published_lessons),
            "lessons__questions",
        ).order_by("title")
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
                continue_candidates.append((prog.last_viewed if prog else None, l, course))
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
        pct = round((completed_count / total) * 100) if total else 0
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

    attempts = list(
        request.user.attempts.select_related("lesson", "lesson__course")[:20]
    )

    latest_by_lesson = {}
    for attempt in request.user.attempts.select_related("lesson", "lesson__course"):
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

    return render(
        request,
        "learning/dashboard_student.html",
        {
            "course_cards": course_cards,
            "continue_item": continue_item,
            "open_courses": open_courses,
            "attempts": attempts,
            "objectives_to_review": objectives_to_review[:10],
            "runs": request.user.practice_runs.order_by("-pk")[:10],
            "sim_attempts": request.user.simulation_attempts.select_related(
                "simulation"
            )[:10],
            "recommendations": student_recommendations(request.user),
            "saved_models": saved_models,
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
    all_attempts = list(
        Attempt.objects.filter(lesson_id__in=lesson_ids)
        .select_related("student", "lesson", "lesson__course")
        .order_by("pk")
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

    assigned_sims = list(
        Simulation.objects.filter(course__in=assigned_courses)
        .select_related("course")
        .prefetch_related("steps")
        .order_by("course__title", "title")
    )
    resource_count = CourseResource.objects.filter(course__in=assigned_courses).count()

    return render(
        request,
        "learning/dashboard_faculty.html",
        {
            "course_cards": course_cards,
            "assigned_sims": assigned_sims,
            "resource_count": resource_count,
            "stats": {
                "courses": len(assigned_courses),
                "students": len(total_students),
                "published": published_count,
                "drafts": draft_count,
                "submissions": len(all_attempts),
            },
            "frequently_missed": frequently_missed,
            "recent_submissions": annotated_submissions[:15],
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_lesson_create(request, course_pk=None):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    initial = {}
    if course_pk is not None:
        course = _faculty_course_or_404(request.user, course_pk)
        initial["course"] = course
    elif not Course.objects.filter(instructor=request.user).exists() and not is_admin_user(request.user):
        messages.warning(
            request, "An administrator must assign a course to you before you can create lessons."
        )
        return redirect("faculty_dashboard")

    form = FacultyLessonForm(
        request.POST if request.method == "POST" else None,
        initial=initial,
        user=request.user,
    )
    if form.is_valid():
        lesson = form.save(commit=False)
        if not is_admin_user(request.user) and lesson.course.instructor_id != request.user.pk:
            raise Http404
        lesson.public_sample = False
        lesson.save()
        messages.success(request, f"Lesson '{lesson.title}' created.")
        return redirect("faculty_lesson_questions", pk=lesson.pk)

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
    lesson = _faculty_lesson_or_404(request.user, pk)
    form = FacultyLessonForm(
        request.POST if request.method == "POST" else None,
        instance=lesson,
        user=request.user,
        lock_course=True,
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.course = lesson.course
        updated.public_sample = lesson.public_sample
        updated.save()
        messages.success(request, f"Saved changes to '{updated.title}'.")
        return redirect("faculty_dashboard")

    return render(
        request,
        "learning/faculty_lesson_form.html",
        {"form": form, "lesson": lesson, "mode": "edit"},
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_lesson_questions(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    lesson = _faculty_lesson_or_404(request.user, pk)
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
    qs = Question.objects.select_related("lesson", "lesson__course")
    if not is_admin_user(request.user):
        qs = qs.filter(lesson__course__instructor=request.user)
    question = get_object_or_404(qs, pk=pk)
    form = QuestionForm(
        request.POST if request.method == "POST" else None, instance=question
    )
    if form.is_valid():
        form.save()
        messages.success(request, "Question updated. Existing student grade snapshots are preserved.")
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
    qs = Question.objects.select_related("lesson", "lesson__course")
    if not is_admin_user(request.user):
        qs = qs.filter(lesson__course__instructor=request.user)
    question = get_object_or_404(qs, pk=pk)
    lesson_id = question.lesson_id
    question.delete()
    messages.success(request, "Question deleted. Past student attempts remain intact.")
    return redirect("faculty_lesson_questions", pk=lesson_id)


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
    users_qs = User.objects.select_related("profile").prefetch_related("groups").order_by("username")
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
            is_active=True, is_staff=True, groups__name=FACULTY_GROUP_NAME, is_superuser=False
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
                messages.error(request, f"No active user found with username '{username}'.")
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
    candidates = User.objects.filter(is_active=True).exclude(pk__in=enrolled_ids).order_by("username")[:50]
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


@require_http_methods(["GET", "POST"])
def lesson(request, pk):
    if (
        request.method == "GET"
        and request.GET.get("preview") == "1"
        and is_faculty_user(request.user)
    ):
        obj = _faculty_lesson_or_404(request.user, pk)
    else:
        obj = accessible_lesson(request.user, pk)

    enrolled = (
        request.user.is_authenticated
        and obj.course.students.filter(pk=request.user.pk).exists()
    )
    progress = None
    if enrolled and obj.published:
        with transaction.atomic():
            progress, _ = LessonProgress.objects.get_or_create(
                student=request.user, lesson=obj
            )
            if request.method == "POST" and "mark_complete" in request.POST:
                done = request.POST.get("mark_complete") == "1"
                progress.completed = done
                progress.completed_at = timezone.now() if done else None
                progress.save(update_fields=["completed", "completed_at", "last_viewed"])
                messages.success(
                    request,
                    "Lesson marked as completed." if done else "Lesson marked as in progress.",
                )
                return redirect("lesson", pk=obj.pk)
            progress.save(update_fields=["last_viewed"])

    resources = list(
        CourseResource.objects.filter(
            Q(lesson=obj) | (Q(course=obj.course) & Q(atlas_topic=obj.atlas_topic) if obj.atlas_topic else Q(pk__in=[]))
        )
        .distinct()
        .order_by("-created")
    )
    return render(
        request,
        "learning/lesson.html",
        {
            "lesson": obj,
            "enrolled": enrolled,
            "progress": progress,
            "resources": resources,
        },
    )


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
    lesson = accessible_lesson(request.user, pk)
    enrolled = (
        request.user.is_authenticated
        and lesson.course.students.filter(pk=request.user.pk).exists()
    )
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
                passed, matched, missing = _evaluate_structured_answer(
                    q, response_text
                )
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
            with transaction.atomic():
                attempt = Attempt.objects.create(
                    student=request.user, lesson=lesson, score=score, answers=answers
                )
                LessonProgress.objects.update_or_create(
                    student=request.user,
                    lesson=lesson,
                    defaults={"completed": True, "completed_at": timezone.now()},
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
    if not is_faculty_user(request.user):
        raise Http404
    qs = Lesson.objects.select_related("course")
    if not is_admin_user(request.user):
        qs = qs.filter(course__instructor=request.user)
    lesson = get_object_or_404(qs, pk=pk)
    count, missed, annotated = _first_attempt_stats(lesson.attempts)
    return render(
        request,
        "learning/report.html",
        {
            "lesson": lesson,
            "missed": missed.most_common(),
            "count": count,
            "attempts": [row["attempt"] for row in annotated],
            "annotated_attempts": annotated,
        },
    )
