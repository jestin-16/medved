import secrets

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.db import IntegrityError, transaction
from django.db.models import Prefetch, Q
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from .atlas import TOPICS, atlas_counts, model_keys, preview_data
from .forms import (
    FacultyApplyForm,
    FacultyRegistrationForm,
    LegacySignupForm,
    ProfileForm,
    StudentRegistrationForm,
    _split_name,
)
from .models import (
    DISCIPLINE_CHOICES,
    Bookmark,
    Course,
    FacultyApplication,
    Lesson,
    PracticeRun,
    RoleAuditEntry,
    Simulation,
)
from .roles import (
    ensure_profile,
    is_faculty_user,
    safe_login_redirect_url,
)


def home(request):
    if "model" in request.GET:
        return redirect(f"{reverse('atlas')}?{request.GET.urlencode()}")

    published_lessons = Prefetch(
        "lessons",
        queryset=Lesson.objects.filter(published=True).order_by("pk"),
    )
    foundations = (
        Course.objects.filter(title="3D anatomy foundations")
        .prefetch_related(published_lessons)
        .first()
    )
    if foundations is None:
        foundations = (
            Course.objects.filter(open_enrolment=True)
            .prefetch_related(published_lessons)
            .first()
        )
    foundations_enrolled = (
        bool(
            foundations
            and request.user.is_authenticated
            and foundations.students.filter(pk=request.user.pk).exists()
        )
    )
    sample = (
        Lesson.objects.filter(public_sample=True, published=True)
        .select_related("course")
        .first()
    )
    featured_keys = ["heart", "brain", "skull"]
    featured_models = [
        {"key": key, **TOPICS[key]}
        for key in featured_keys
        if key in TOPICS
    ]
    return render(
        request,
        "learning/home.html",
        {
            "featured_models": featured_models,
            "counts": atlas_counts(),
            "preview": preview_data(featured_keys),
            "foundations": foundations,
            "foundations_enrolled": foundations_enrolled,
            "sample": sample,
            "topic_count": len(TOPICS),
        },
    )


def atlas(request):
    saved = (
        request.user.bookmarks.values_list("key", flat=True)
        if request.user.is_authenticated
        else request.session.get("saved", [])
    )
    return render(
        request,
        "learning/atlas.html",
        {
            "topics": TOPICS,
            "saved": list(saved),
            "sample": Lesson.objects.filter(public_sample=True, published=True).first(),
        },
    )


@require_POST
@login_required
def enrol(request, pk):
    course = get_object_or_404(Course, pk=pk, open_enrolment=True)
    course.students.add(request.user)
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url:
        return redirect(safe_login_redirect_url(request, request.user, next_url))
    return redirect("courses")


def library(request):
    discipline = request.GET.get("discipline", "").strip()
    q = request.GET.get("q", "").strip()

    courses_qs = Course.objects.filter(open_enrolment=True)
    if request.user.is_authenticated:
        courses_qs = courses_qs.exclude(students=request.user)
    if discipline:
        courses_qs = courses_qs.filter(discipline=discipline)
    if q:
        courses_qs = courses_qs.filter(
            Q(title__icontains=q) | Q(subject__icontains=q)
        )

    lessons_qs = Lesson.objects.filter(
        public_sample=True, published=True
    ).select_related("course")
    if discipline:
        lessons_qs = lessons_qs.filter(course__discipline=discipline)
    if q:
        lessons_qs = lessons_qs.filter(
            Q(title__icontains=q) | Q(body__icontains=q)
        )

    sim_filter = Q(public_sample=True)
    if request.user.is_authenticated:
        sim_filter |= Q(course__students=request.user) | Q(
            course__instructor=request.user
        )
    sims_qs = Simulation.objects.filter(sim_filter, published=True).select_related(
        "course"
    ).distinct()
    if discipline:
        sims_qs = sims_qs.filter(discipline=discipline)
    if q:
        sims_qs = sims_qs.filter(Q(title__icontains=q) | Q(overview__icontains=q))

    filtered_topics = TOPICS
    if q:
        ql = q.lower()
        filtered_topics = {
            k: t
            for k, t in TOPICS.items()
            if ql in t["title"].lower()
            or ql in t["system"].lower()
            or ql in t["overview"].lower()
        }

    return render(
        request,
        "learning/library.html",
        {
            "topics": filtered_topics,
            "open_courses": courses_qs.order_by("title"),
            "lessons": lessons_qs,
            "simulations": sims_qs[:6],
            "disciplines": DISCIPLINE_CHOICES,
            "discipline": discipline,
            "q": q,
        },
    )


@require_POST
def bookmark(request):
    key = request.POST.get("key")
    if key not in model_keys():
        return HttpResponseBadRequest()
    save = request.POST.get("save") == "1"
    if request.user.is_authenticated:
        if save:
            request.user.bookmarks.get_or_create(key=key)
        else:
            request.user.bookmarks.filter(key=key).delete()
    else:
        saved = set(request.session.get("saved", []))
        (saved.add if save else saved.discard)(key)
        request.session["saved"] = sorted(saved)
    return JsonResponse({"saved": save})


def claim_saved(request):
    keys = request.session.pop("saved", [])
    if keys:
        Bookmark.objects.bulk_create(
            [Bookmark(student=request.user, key=key) for key in keys],
            ignore_conflicts=True,
        )


class StudentLogin(LoginView):
    template_name = "learning/login.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        claim_saved(self.request)
        return response

    def get_success_url(self):
        candidate = self.request.POST.get(self.redirect_field_name) or self.request.GET.get(
            self.redirect_field_name
        )
        return safe_login_redirect_url(self.request, self.request.user, candidate)


@require_http_methods(["GET", "POST"])
def signup(request):
    if request.method == "POST":
        form = LegacySignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            claim_saved(request)
            next_url = request.POST.get("next") or request.GET.get("next")
            return redirect(safe_login_redirect_url(request, user, next_url))
        return render(
            request,
            "learning/signup_student.html",
            {"form": form, "next": request.POST.get("next", "")},
        )
    return render(
        request,
        "learning/signup.html",
        {"next": request.GET.get("next", "")},
    )


@require_http_methods(["GET", "POST"])
def signup_student(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")
    form = StudentRegistrationForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        claim_saved(request)
        messages.success(request, "Student account created. Welcome to MEDVED.")
        return redirect(safe_login_redirect_url(request, user, next_url))
    return render(
        request,
        "learning/signup_student.html",
        {"form": form, "next": next_url},
    )


@require_http_methods(["GET", "POST"])
def signup_faculty(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")
    form = FacultyRegistrationForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        claim_saved(request)
        messages.info(
            request,
            "Account created and faculty request submitted. You have full learner access while an administrator reviews your request.",
        )
        return redirect(safe_login_redirect_url(request, user, next_url))
    return render(
        request,
        "learning/signup_faculty.html",
        {"form": form, "next": next_url},
    )


@login_required
@require_http_methods(["GET", "POST"])
def account_profile(request):
    profile = ensure_profile(request.user)
    initial = {
        "full_name": profile.full_name or request.user.get_full_name(),
        "email": request.user.email,
        "institution": profile.institution,
        "department": profile.department,
    }
    form = ProfileForm(
        request.POST if request.method == "POST" else None,
        initial=initial,
        user=request.user,
    )
    if form.is_valid():
        full_name = form.cleaned_data["full_name"].strip()
        first, last = _split_name(full_name)
        request.user.first_name = first
        request.user.last_name = last
        request.user.email = form.cleaned_data["email"]
        request.user.save(update_fields=["first_name", "last_name", "email"])
        profile.full_name = full_name
        profile.institution = form.cleaned_data["institution"].strip()
        profile.department = form.cleaned_data["department"].strip()
        profile.save(
            update_fields=["full_name", "institution", "department", "updated"]
        )
        messages.success(request, "Profile updated.")
        return redirect("account_profile")
    latest_app = request.user.faculty_applications.first()
    return render(
        request,
        "learning/account_profile.html",
        {
            "form": form,
            "profile": profile,
            "latest_application": latest_app,
            "is_faculty": is_faculty_user(request.user),
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_apply(request):
    profile = ensure_profile(request.user)
    latest_app = request.user.faculty_applications.first()
    pending_app = request.user.faculty_applications.filter(
        status=FacultyApplication.STATUS_PENDING
    ).first()
    approved = is_faculty_user(request.user)

    form = FacultyApplyForm(
        request.POST if request.method == "POST" else None,
        initial={
            "institution": profile.institution,
            "department": profile.department,
        },
    )
    if request.method == "POST":
        if approved:
            messages.info(request, "Your account already has faculty access.")
            return redirect("faculty_dashboard")
        if pending_app:
            messages.warning(
                request,
                "You already have a pending faculty application under review.",
            )
            return redirect("faculty_apply")
        if form.is_valid():
            institution = form.cleaned_data["institution"].strip()
            department = form.cleaned_data["department"].strip()
            rationale = form.cleaned_data["rationale"].strip()
            try:
                with transaction.atomic():
                    profile.institution = institution
                    profile.department = department
                    profile.save(
                        update_fields=["institution", "department", "updated"]
                    )
                    FacultyApplication.objects.create(
                        applicant=request.user,
                        institution=institution,
                        department=department,
                        rationale=rationale,
                        status=FacultyApplication.STATUS_PENDING,
                    )
                    RoleAuditEntry.objects.create(
                        target=request.user,
                        actor=request.user,
                        action="submitted",
                        note=f"{institution} / {department}",
                    )
                messages.success(
                    request,
                    "Faculty application submitted. An administrator will review your request.",
                )
                return redirect("faculty_apply")
            except IntegrityError:
                messages.warning(
                    request,
                    "You already have a pending faculty application under review.",
                )
                return redirect("faculty_apply")

    return render(
        request,
        "learning/faculty_apply.html",
        {
            "form": form,
            "latest_application": latest_app,
            "pending_application": pending_app,
            "approved_faculty": approved,
            "applications": request.user.faculty_applications.all()[:10],
        },
    )


def new_round():
    rng = secrets.SystemRandom()
    questions = []
    for answer in rng.sample(list(TOPICS), 5):
        options = rng.sample(sorted(set(TOPICS) - {answer}), 3) + [answer]
        rng.shuffle(options)
        questions.append({"answer": answer, "options": options})
    return {"id": secrets.token_hex(8), "questions": questions, "answers": []}


@require_http_methods(["GET", "POST"])
def practice(request):
    game = request.session.get("practice")
    if request.method == "POST":
        if request.POST.get("restart"):
            request.session.pop("practice", None)
            return redirect("practice")
        if not game or request.POST.get("token") != game["id"]:
            return redirect("practice")
        index = len(game["answers"])
        if index >= len(game["questions"]) or request.POST.get("index") != str(index):
            return redirect("practice")
        question = game["questions"][index]
        picked = request.POST.get("choice")
        if picked not in question["options"]:
            return HttpResponseBadRequest("Select one of the provided choices.")
        key = question["answer"]
        game["answers"].append(
            {
                "key": key,
                "title": TOPICS[key]["title"],
                "selected": TOPICS[picked]["title"],
                "passed": picked == key,
            }
        )
        if len(game["answers"]) == len(game["questions"]):
            game["score"] = sum(a["passed"] for a in game["answers"])
            if request.user.is_authenticated:
                PracticeRun.objects.create(
                    student=request.user, score=game["score"], answers=game["answers"]
                )
        request.session["practice"] = game
        return redirect("practice")
    if not game:
        game = request.session["practice"] = new_round()
    ctx = {"game": game}
    if "score" not in game:
        question = game["questions"][len(game["answers"])]
        ctx.update(
            key=question["answer"],
            choices=[(k, TOPICS[k]["title"]) for k in question["options"]],
        )
    return render(request, "learning/practice.html", ctx)
