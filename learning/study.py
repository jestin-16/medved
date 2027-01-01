import secrets

from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from .anatomy import BY_SAMPLE
from .atlas import TOPICS, atlas_counts, model_keys
from .models import (
    DISCIPLINE_CHOICES,
    CurriculumLink,
    Course,
    Lesson,
    PracticeRun,
    Simulation,
)
from .views.accounts import (
    StudentLogin,
    account_profile,
    claim_saved,
    faculty_apply,
    signup,
    signup_faculty,
    signup_student,
)
from .views.courses import enrol


def home(request):
    if "model" in request.GET:
        return redirect(f"{reverse('atlas')}?{request.GET.urlencode()}")

    return render(
        request,
        "learning/home.html",
        {
            "counts": atlas_counts(),
            "topic_count": len(TOPICS),
            "models": [
                ("brain", TOPICS["brain"]["title"], "Rotate the brain to find the cerebellum."),
                ("heart", TOPICS["heart"]["title"], "Trace the arch of the aorta above the heart."),
                ("skull", TOPICS["skull"]["title"], "Find the large opening at the base of the skull."),
            ],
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

    # On the overview group the ten study samples in one entry. Search still
    # returns individual matches, including lessons detached from a study map.
    series = False
    if not q:
        series_ids = CurriculumLink.objects.filter(
            status__in=[CurriculumLink.Status.SAMPLE, CurriculumLink.Status.REVIEWED],
            unit__startswith="nursing-2021-p01-anat105-",
            lesson__sample_key__in=BY_SAMPLE,
        ).values("lesson_id")
        series = lessons_qs.filter(pk__in=series_ids).exists()
        lessons_qs = lessons_qs.exclude(pk__in=series_ids)
    sim_filter = Q(public_sample=True)
    if request.user.is_authenticated:
        sim_filter |= Q(course__students=request.user) | Q(
            course__instructor=request.user
        )
    sims_qs = Simulation.objects.filter(
        sim_filter, published=True, is_archived=False
    ).select_related("course").distinct()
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
            "series": series,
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
