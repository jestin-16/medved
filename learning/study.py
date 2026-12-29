import secrets

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.db.models import Prefetch
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from .atlas import TOPICS, model_keys
from .models import Bookmark, Course, Lesson, PracticeRun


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
    return redirect("courses")


def library(request):
    return render(
        request,
        "learning/library.html",
        {
            "topics": TOPICS,
            "open_courses": Course.objects.filter(open_enrolment=True).exclude(
                students=request.user
            )
            if request.user.is_authenticated
            else Course.objects.filter(open_enrolment=True),
            "lessons": Lesson.objects.filter(
                public_sample=True, published=True
            ).select_related("course"),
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


def signup(request):
    form = UserCreationForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        claim_saved(request)
        return redirect("home")
    return render(request, "learning/signup.html", {"form": form})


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
