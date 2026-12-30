import json
from collections import Counter

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Prefetch, Q
from django.http import FileResponse, Http404, HttpResponse, HttpResponseForbidden, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from .assistant import (
    answer_query,
    generate_practice_questions,
    student_recommendations,
    summarize_text,
)
from .forms import (
    CourseResourceForm,
    SimulationChoiceForm,
    SimulationForm,
    SimulationStepForm,
)
from .models import (
    Attempt,
    Course,
    CourseResource,
    Lesson,
    LessonProgress,
    Question,
    Simulation,
    SimulationAttempt,
    SimulationChoice,
    SimulationStep,
    TutorMessage,
    TutorSession,
)
from .roles import is_admin_user, is_faculty_user


def _accessible_resources_qs(user):
    allowed = Q(lesson__public_sample=True) | Q(course__open_enrolment=True)
    if user and user.is_authenticated:
        allowed |= Q(course__students=user) | Q(course__instructor=user)
    return (
        CourseResource.objects.select_related("course", "lesson")
        .filter(allowed)
        .distinct()
    )


def _accessible_simulations_qs(user):
    allowed = Q(public_sample=True)
    if user and user.is_authenticated:
        allowed |= Q(course__students=user) | Q(course__instructor=user)
    return (
        Simulation.objects.select_related("course")
        .filter(allowed, published=True)
        .distinct()
    )


def _faculty_simulation_or_404(user, pk):
    qs = Simulation.objects.select_related("course")
    if not is_admin_user(user):
        qs = qs.filter(course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def _faculty_resource_or_404(user, pk):
    qs = CourseResource.objects.select_related("course", "lesson")
    if not is_admin_user(user):
        qs = qs.filter(course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def _faculty_step_or_404(user, pk):
    qs = SimulationStep.objects.select_related("simulation", "simulation__course")
    if not is_admin_user(user):
        qs = qs.filter(simulation__course__instructor=user)
    return get_object_or_404(qs, pk=pk)


def _faculty_choice_or_404(user, pk):
    qs = SimulationChoice.objects.select_related(
        "step", "step__simulation", "step__simulation__course"
    )
    if not is_admin_user(user):
        qs = qs.filter(step__simulation__course__instructor=user)
    return get_object_or_404(qs, pk=pk)


@require_GET
def atlas_resources_api(request):
    topic = request.GET.get("topic", "").strip()
    if not topic:
        return JsonResponse({"resources": [], "lessons": []})

    resources = []
    for r in _accessible_resources_qs(request.user).filter(atlas_topic=topic)[:8]:
        url = (
            reverse("resource_download", args=[r.pk])
            if r.file
            else (
                r.external_url
                or (reverse("lesson", args=[r.lesson_id]) if r.lesson_id else reverse("library"))
            )
        )
        resources.append(
            {
                "id": r.pk,
                "title": r.title,
                "type": r.get_resource_type_display(),
                "summary": r.summary[:160],
                "url": url,
                "external": bool(r.external_url and not r.file),
            }
        )

    lesson_allowed = Q(public_sample=True)
    if request.user.is_authenticated:
        lesson_allowed |= Q(course__students=request.user) | Q(
            course__instructor=request.user
        )
    lessons = [
        {
            "id": l.pk,
            "title": l.title,
            "course": l.course.title,
            "url": reverse("lesson", args=[l.pk]),
        }
        for l in Lesson.objects.select_related("course")
        .filter(lesson_allowed, published=True, atlas_topic=topic)
        .distinct()[:5]
    ]
    return JsonResponse({"resources": resources, "lessons": lessons})


def resource_download(request, pk):
    resource = get_object_or_404(_accessible_resources_qs(request.user), pk=pk)
    if not resource.file:
        raise Http404("No file attached to this resource.")
    return FileResponse(resource.file.open("rb"), as_attachment=False)


# --- Module 3: Virtual Medical & Healthcare Simulations ---


def simulations(request):
    discipline = request.GET.get("discipline", "").strip()
    mode = request.GET.get("mode", "").strip()
    qs = _accessible_simulations_qs(request.user).prefetch_related("steps")
    if discipline:
        qs = qs.filter(discipline=discipline)
    if mode:
        qs = qs.filter(mode=mode)
    user_attempts = {}
    if request.user.is_authenticated:
        for att in request.user.simulation_attempts.select_related("simulation"):
            user_attempts.setdefault(att.simulation_id, att)
    rows = [{"sim": s, "latest": user_attempts.get(s.pk)} for s in qs]
    return render(
        request,
        "learning/simulations.html",
        {
            "rows": rows,
            "discipline": discipline,
            "mode": mode,
        },
    )


def simulation_detail(request, pk):
    sim = get_object_or_404(
        _accessible_simulations_qs(request.user).prefetch_related("steps__choices"),
        pk=pk,
    )
    attempts = (
        list(sim.attempts.filter(student=request.user)[:10])
        if request.user.is_authenticated
        else []
    )
    return render(
        request,
        "learning/simulation_detail.html",
        {
            "sim": sim,
            "steps_count": sim.steps.count(),
            "attempts": attempts,
        },
    )


def _compute_sim_max_score(sim):
    total = 0
    for step in sim.steps.prefetch_related("choices"):
        pts = [c.points for c in step.choices.all()]
        if pts:
            total += max(pts)
    return total


@require_http_methods(["GET", "POST"])
def simulation_play(request, pk):
    sim = get_object_or_404(
        _accessible_simulations_qs(request.user).prefetch_related("steps__choices"),
        pk=pk,
    )
    steps = list(sim.steps.order_by("step_order", "pk"))
    if not steps:
        messages.info(request, "This simulation has no steps yet.")
        return redirect("simulation_detail", pk=sim.pk)

    first_step = steps[0]
    max_score = _compute_sim_max_score(sim)

    if request.user.is_authenticated:
        attempt = (
            SimulationAttempt.objects.filter(
                student=request.user, simulation=sim, completed=False
            )
            .select_related("current_step")
            .first()
        )
        if request.method == "POST" and request.POST.get("restart") == "1":
            attempt = SimulationAttempt.objects.create(
                student=request.user,
                simulation=sim,
                current_step=first_step,
                max_score=max_score,
                history=[],
            )
            return redirect("simulation_play", pk=sim.pk)

        if attempt is None:
            attempt = SimulationAttempt.objects.create(
                student=request.user,
                simulation=sim,
                current_step=first_step,
                max_score=max_score,
                history=[],
            )

        current_step = attempt.current_step or first_step
        if request.method == "POST" and request.POST.get("choice_id"):
            choice = get_object_or_404(
                SimulationChoice,
                pk=request.POST.get("choice_id"),
                step=current_step,
            )
            history = list(attempt.history)
            history.append(
                {
                    "step_id": current_step.pk,
                    "step_title": current_step.title,
                    "choice_label": choice.label,
                    "is_optimal": choice.is_optimal,
                    "points": choice.points,
                    "feedback": choice.feedback,
                }
            )
            attempt.history = history
            attempt.score += choice.points
            if choice.next_step_id and not choice.next_step.is_terminal:
                attempt.current_step = choice.next_step
                attempt.save(update_fields=["history", "score", "current_step"])
                return redirect("simulation_play", pk=sim.pk)
            # Terminal step reached or no next step
            if choice.next_step_id and choice.next_step.is_terminal:
                history.append(
                    {
                        "step_id": choice.next_step.pk,
                        "step_title": choice.next_step.title,
                        "choice_label": "Outcome reached",
                        "is_optimal": choice.is_optimal,
                        "points": 0,
                        "feedback": choice.next_step.prompt,
                    }
                )
                attempt.history = history
                attempt.current_step = choice.next_step
            attempt.completed = True
            attempt.completed_at = timezone.now()
            attempt.save(
                update_fields=["history", "score", "current_step", "completed", "completed_at"]
            )
            return redirect("simulation_attempt_detail", pk=attempt.pk)

        return render(
            request,
            "learning/simulation_play.html",
            {
                "sim": sim,
                "step": current_step,
                "choices": current_step.choices.all(),
                "history": attempt.history,
                "score": attempt.score,
                "max_score": attempt.max_score,
            },
        )

    # Guest mode on public_sample simulation via session
    session_key = f"sim_{sim.pk}"
    state = request.session.get(session_key)
    if request.method == "POST" and request.POST.get("restart") == "1":
        state = None
    if not state:
        state = {
            "step_id": first_step.pk,
            "history": [],
            "score": 0,
            "max_score": max_score,
            "completed": False,
        }
        request.session[session_key] = state

    current_step = get_object_or_404(SimulationStep, pk=state["step_id"], simulation=sim)
    if request.method == "POST" and request.POST.get("choice_id") and not state["completed"]:
        choice = get_object_or_404(
            SimulationChoice, pk=request.POST.get("choice_id"), step=current_step
        )
        state["history"].append(
            {
                "step_id": current_step.pk,
                "step_title": current_step.title,
                "choice_label": choice.label,
                "is_optimal": choice.is_optimal,
                "points": choice.points,
                "feedback": choice.feedback,
            }
        )
        state["score"] += choice.points
        if choice.next_step_id and not choice.next_step.is_terminal:
            state["step_id"] = choice.next_step_id
        else:
            if choice.next_step_id and choice.next_step.is_terminal:
                state["history"].append(
                    {
                        "step_id": choice.next_step.pk,
                        "step_title": choice.next_step.title,
                        "choice_label": "Outcome reached",
                        "is_optimal": choice.is_optimal,
                        "points": 0,
                        "feedback": choice.next_step.prompt,
                    }
                )
            state["completed"] = True
        request.session[session_key] = state
        return redirect("simulation_play", pk=sim.pk)

    if state["completed"]:
        return render(
            request,
            "learning/simulation_result.html",
            {
                "sim": sim,
                "history": state["history"],
                "score": state["score"],
                "max_score": state["max_score"],
                "saved": False,
            },
        )

    return render(
        request,
        "learning/simulation_play.html",
        {
            "sim": sim,
            "step": current_step,
            "choices": current_step.choices.all(),
            "history": state["history"],
            "score": state["score"],
            "max_score": state["max_score"],
        },
    )


@login_required
def simulation_attempt_detail(request, pk):
    attempt = get_object_or_404(
        SimulationAttempt.objects.select_related("simulation", "simulation__course"),
        pk=pk,
    )
    allowed = attempt.student_id == request.user.pk or (
        is_faculty_user(request.user)
        and (
            is_admin_user(request.user)
            or attempt.simulation.course.instructor_id == request.user.pk
        )
    )
    if not allowed:
        raise Http404
    return render(
        request,
        "learning/simulation_result.html",
        {
            "sim": attempt.simulation,
            "attempt": attempt,
            "history": attempt.history,
            "score": attempt.score,
            "max_score": attempt.max_score,
            "saved": True,
        },
    )


# --- Module 4: AI-Powered Learning Assistant ---


@require_http_methods(["GET", "POST"])
def assistant_view(request):
    lesson_filter = Q(public_sample=True)
    if request.user.is_authenticated:
        lesson_filter |= Q(course__students=request.user) | Q(
            course__instructor=request.user
        )
    accessible_lessons = list(
        Lesson.objects.select_related("course")
        .filter(lesson_filter, published=True)
        .distinct()
        .order_by("course__title", "title")
    )
    accessible_resources = list(
        _accessible_resources_qs(request.user).filter(approved_for_ai=True)[:30]
    )
    teachable_lessons = (
        list(
            Lesson.objects.filter(course__instructor=request.user).order_by("title")
            if not is_admin_user(request.user)
            else Lesson.objects.all().order_by("title")
        )
        if is_faculty_user(request.user)
        else []
    )

    session = None
    messages_list = []
    guest_reply = None
    summary_result = None
    generated_questions = None
    selected_source_label = ""

    if request.user.is_authenticated:
        session_id = request.GET.get("session") or request.POST.get("session_id")
        if session_id:
            session = TutorSession.objects.filter(
                pk=session_id, user=request.user
            ).first()
        if session is None:
            session = TutorSession.objects.filter(user=request.user).first()
        if session is None:
            session = TutorSession.objects.create(
                user=request.user, title="Anatomy & Course Study"
            )

    if request.method == "POST":
        action = request.POST.get("action", "ask")
        if action == "ask":
            prompt = request.POST.get("prompt", "").strip()
            course_id = request.POST.get("course_id") or None
            if prompt:
                result = answer_query(request.user, prompt, course_id=course_id)
                if request.user.is_authenticated and session is not None:
                    TutorMessage.objects.create(
                        session=session,
                        role=TutorMessage.ROLE_USER,
                        content=prompt,
                    )
                    TutorMessage.objects.create(
                        session=session,
                        role=TutorMessage.ROLE_ASSISTANT,
                        content=result["answer"],
                        citations=result["citations"],
                        engine=result["engine"],
                    )
                    session.save(update_fields=["updated"])
                    return redirect(f"{reverse('assistant')}?session={session.pk}")
                else:
                    guest_reply = {"prompt": prompt, **result}
        elif action in {"summarize", "generate_questions"}:
            source_ref = request.POST.get("source_ref", "")
            title = ""
            body = ""
            atlas_topic = ""
            if source_ref.startswith("lesson:"):
                lid = source_ref.split(":", 1)[1]
                l = get_object_or_404(
                    Lesson.objects.filter(lesson_filter, published=True).distinct(),
                    pk=lid,
                )
                title, body, atlas_topic = l.title, l.body, l.atlas_topic
            elif source_ref.startswith("resource:"):
                rid = source_ref.split(":", 1)[1]
                r = get_object_or_404(
                    _accessible_resources_qs(request.user).filter(approved_for_ai=True),
                    pk=rid,
                )
                title = r.title
                body = "\n\n".join(p for p in [r.summary, r.content] if p)
                atlas_topic = r.atlas_topic

            selected_source_label = title
            if body:
                if action == "summarize":
                    summary_result = summarize_text(title, body, atlas_topic)
                else:
                    generated_questions = generate_practice_questions(
                        title, body, atlas_topic, count=3
                    )
        elif action == "new_session" and request.user.is_authenticated:
            session = TutorSession.objects.create(
                user=request.user, title="New study chat"
            )
            return redirect(f"{reverse('assistant')}?session={session.pk}")

    if session is not None:
        messages_list = list(session.messages.all())

    enrolled_courses = (
        list(request.user.courses.all()) if request.user.is_authenticated else []
    )
    return render(
        request,
        "learning/assistant.html",
        {
            "session": session,
            "sessions": request.user.tutor_sessions.all()[:8]
            if request.user.is_authenticated
            else [],
            "chat_messages": messages_list,
            "guest_reply": guest_reply,
            "accessible_lessons": accessible_lessons,
            "accessible_resources": accessible_resources,
            "teachable_lessons": teachable_lessons,
            "enrolled_courses": enrolled_courses,
            "summary_result": summary_result,
            "generated_questions": generated_questions,
            "selected_source_label": selected_source_label,
            "recommendations": student_recommendations(request.user),
        },
    )


@login_required
@require_POST
def assistant_save_question(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    lesson_id = request.POST.get("lesson_id")
    qs = Lesson.objects.all()
    if not is_admin_user(request.user):
        qs = qs.filter(course__instructor=request.user)
    lesson = get_object_or_404(qs, pk=lesson_id)
    qtype = request.POST.get("question_type", Question.TYPE_MCQ)
    if qtype not in {Question.TYPE_MCQ, Question.TYPE_STRUCTURED}:
        qtype = Question.TYPE_MCQ
    Question.objects.create(
        lesson=lesson,
        question_type=qtype,
        objective=request.POST.get("objective", "")[:120],
        prompt=request.POST.get("prompt", ""),
        option_a=request.POST.get("option_a", "")[:200],
        option_b=request.POST.get("option_b", "")[:200],
        option_c=request.POST.get("option_c", "")[:200],
        correct=request.POST.get("correct", "")[:1],
        expected_keywords=request.POST.get("expected_keywords", ""),
        model_answer=request.POST.get("model_answer", ""),
        explanation=request.POST.get("explanation", ""),
    )
    messages.success(request, f"Saved generated question to '{lesson.title}'.")
    return redirect("faculty_lesson_questions", pk=lesson.pk)


# --- Module 6: Faculty Resources, Simulations & Learning Analytics ---


@login_required
@require_http_methods(["GET", "POST"])
def faculty_resources(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    form = CourseResourceForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
        user=request.user,
    )
    if form.is_valid():
        res = form.save(commit=False)
        if not is_admin_user(request.user) and res.course.instructor_id != request.user.pk:
            raise Http404
        res.created_by = request.user
        res.save()
        messages.success(request, f"Resource '{res.title}' saved.")
        return redirect("faculty_resources")

    qs = CourseResource.objects.select_related("course", "lesson")
    if not is_admin_user(request.user):
        qs = qs.filter(course__instructor=request.user)
    return render(
        request,
        "learning/faculty_resources.html",
        {"form": form, "resources": qs},
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_resource_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    res = _faculty_resource_or_404(request.user, pk)
    form = CourseResourceForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
        instance=res,
        user=request.user,
        lock_course=True,
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.course = res.course
        updated.created_by = res.created_by
        if updated.lesson_id and updated.lesson.course_id != res.course_id:
            form.add_error("lesson", "Choose a lesson from the same course.")
        else:
            updated.save()
            messages.success(request, f"Updated resource '{updated.title}'.")
            return redirect("faculty_resources")
    return render(
        request,
        "learning/faculty_resource_edit.html",
        {"form": form, "resource": res},
    )


@login_required
@require_POST
def faculty_resource_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    res = _faculty_resource_or_404(request.user, pk)
    res.delete()
    messages.success(request, "Resource deleted.")
    return redirect("faculty_resources")


@login_required
@require_http_methods(["GET", "POST"])
def faculty_simulation_create(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    form = SimulationForm(
        request.POST if request.method == "POST" else None, user=request.user
    )
    if form.is_valid():
        sim = form.save(commit=False)
        if not is_admin_user(request.user) and sim.course.instructor_id != request.user.pk:
            raise Http404
        sim.public_sample = False
        sim.save()
        messages.success(request, f"Simulation '{sim.title}' created. Now add steps.")
        return redirect("faculty_simulation_edit", pk=sim.pk)
    return render(
        request,
        "learning/faculty_simulation_form.html",
        {"form": form, "mode": "create"},
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_simulation_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    sim = _faculty_simulation_or_404(request.user, pk)
    sim_form = SimulationForm(
        request.POST if request.method == "POST" and request.POST.get("form_kind") == "sim" else None,
        instance=sim,
        user=request.user,
        lock_course=True,
    )
    step_form = SimulationStepForm(
        request.POST if request.method == "POST" and request.POST.get("form_kind") == "step" else None,
    )
    choice_form = SimulationChoiceForm(
        request.POST if request.method == "POST" and request.POST.get("form_kind") == "choice" else None,
        simulation=sim,
    )

    if request.method == "POST":
        kind = request.POST.get("form_kind")
        if kind == "sim" and sim_form.is_valid():
            updated = sim_form.save(commit=False)
            updated.course = sim.course
            updated.public_sample = sim.public_sample
            updated.save()
            messages.success(request, "Simulation settings saved.")
            return redirect("faculty_simulation_edit", pk=sim.pk)
        if kind == "step" and step_form.is_valid():
            step = step_form.save(commit=False)
            step.simulation = sim
            step.save()
            messages.success(request, f"Added step '{step.title}'.")
            return redirect("faculty_simulation_edit", pk=sim.pk)
        if kind == "choice" and choice_form.is_valid():
            step = get_object_or_404(
                SimulationStep, pk=request.POST.get("step_id"), simulation=sim
            )
            choice = choice_form.save(commit=False)
            choice.step = step
            choice.save()
            messages.success(request, f"Added choice to '{step.title}'.")
            return redirect("faculty_simulation_edit", pk=sim.pk)

    steps = sim.steps.prefetch_related("choices__next_step").order_by("step_order", "pk")
    return render(
        request,
        "learning/faculty_simulation_edit.html",
        {
            "sim": sim,
            "sim_form": sim_form,
            "step_form": step_form,
            "choice_form": choice_form,
            "steps": steps,
        },
    )


@login_required
@require_POST
def faculty_simulation_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    sim = _faculty_simulation_or_404(request.user, pk)
    title = sim.title
    sim.delete()
    messages.success(request, f"Simulation '{title}' deleted.")
    return redirect("faculty_dashboard")


@login_required
@require_http_methods(["GET", "POST"])
def faculty_simulation_step_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    step = _faculty_step_or_404(request.user, pk)
    form = SimulationStepForm(
        request.POST if request.method == "POST" else None, instance=step
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.simulation = step.simulation
        updated.save()
        messages.success(request, f"Updated step '{updated.title}'.")
        return redirect("faculty_simulation_edit", pk=step.simulation_id)
    return render(
        request,
        "learning/faculty_simulation_item_edit.html",
        {
            "sim": step.simulation,
            "form": form,
            "item_kind": "step",
            "heading": f"Edit step {step.step_order}",
            "kicker": step.simulation.title,
            "submit_label": "Save step",
        },
    )


@login_required
@require_POST
def faculty_simulation_step_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    step = _faculty_step_or_404(request.user, pk)
    sim_id = step.simulation_id
    title = step.title
    step.delete()
    messages.success(
        request,
        f"Deleted step '{title}'. Past completed attempt histories remain intact.",
    )
    return redirect("faculty_simulation_edit", pk=sim_id)


@login_required
@require_http_methods(["GET", "POST"])
def faculty_simulation_choice_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    choice = _faculty_choice_or_404(request.user, pk)
    sim = choice.step.simulation
    form = SimulationChoiceForm(
        request.POST if request.method == "POST" else None,
        instance=choice,
        simulation=sim,
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.step = choice.step
        updated.save()
        messages.success(request, f"Updated choice '{updated.label}'.")
        return redirect("faculty_simulation_edit", pk=sim.pk)
    return render(
        request,
        "learning/faculty_simulation_item_edit.html",
        {
            "sim": sim,
            "form": form,
            "item_kind": "choice",
            "heading": "Edit branching choice",
            "kicker": f"{sim.title} · Step {choice.step.step_order}: {choice.step.title}",
            "submit_label": "Save choice",
        },
    )


@login_required
@require_POST
def faculty_simulation_choice_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    choice = _faculty_choice_or_404(request.user, pk)
    sim_id = choice.step.simulation_id
    label = choice.label
    choice.delete()
    messages.success(request, f"Deleted choice '{label}'.")
    return redirect("faculty_simulation_edit", pk=sim_id)


@login_required
def faculty_analytics(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")

    courses_qs = Course.objects.prefetch_related("lessons", "students", "simulations")
    if not is_admin_user(request.user):
        courses_qs = courses_qs.filter(instructor=request.user)
    courses_list = list(courses_qs.order_by("title"))

    lesson_ids = [l.pk for c in courses_list for l in c.lessons.all()]
    attempts = list(
        Attempt.objects.filter(lesson_id__in=lesson_ids)
        .select_related("lesson", "student")
        .order_by("pk")
    )
    progress_rows = list(LessonProgress.objects.filter(lesson_id__in=lesson_ids))

    # Course completion bars
    course_metrics = []
    for c in courses_list:
        pub_lessons = [l for l in c.lessons.all() if l.published]
        student_count = c.students.count()
        possible = len(pub_lessons) * student_count
        completed = sum(
            1
            for p in progress_rows
            if p.completed and any(l.pk == p.lesson_id for l in pub_lessons)
        )
        pct = round((completed / possible) * 100) if possible else 0
        course_metrics.append(
            {
                "course": c,
                "students": student_count,
                "published": len(pub_lessons),
                "completion_pct": pct,
                "completed_pairs": completed,
                "possible_pairs": possible,
            }
        )

    # Per-lesson first attempt vs retake accuracy
    lesson_stats = []
    first_seen = set()
    first_scores = Counter()
    first_totals = Counter()
    retake_scores = Counter()
    retake_totals = Counter()
    missed_objectives = Counter()

    for att in attempts:
        pair = (att.lesson_id, att.student_id)
        qcount = len(att.answers) or 1
        pct = round((att.score / qcount) * 100)
        if pair not in first_seen:
            first_seen.add(pair)
            first_scores[att.lesson_id] += pct
            first_totals[att.lesson_id] += 1
            for ans in att.answers:
                if not ans.get("passed"):
                    missed_objectives[(att.lesson.title, ans["objective"])] += 1
        else:
            retake_scores[att.lesson_id] += pct
            retake_totals[att.lesson_id] += 1

    for c in courses_list:
        for l in c.lessons.all():
            if first_totals[l.pk]:
                f_avg = round(first_scores[l.pk] / first_totals[l.pk])
                r_avg = (
                    round(retake_scores[l.pk] / retake_totals[l.pk])
                    if retake_totals[l.pk]
                    else None
                )
                lesson_stats.append(
                    {
                        "lesson": l,
                        "students": first_totals[l.pk],
                        "first_avg": f_avg,
                        "retake_avg": r_avg,
                    }
                )

    sim_ids = [s.pk for c in courses_list for s in c.simulations.all()]
    sim_stats = []
    for sim in Simulation.objects.filter(pk__in=sim_ids):
        done = list(sim.attempts.filter(completed=True))
        if done:
            avg_pct = round(
                sum((a.score / a.max_score * 100) if a.max_score else 0 for a in done)
                / len(done)
            )
            sim_stats.append({"sim": sim, "completions": len(done), "avg_pct": avg_pct})

    return render(
        request,
        "learning/faculty_analytics.html",
        {
            "course_metrics": course_metrics,
            "lesson_stats": lesson_stats,
            "sim_stats": sim_stats,
            "learning_gaps": [
                {"lesson": k[0], "objective": k[1], "misses": v}
                for k, v in missed_objectives.most_common(12)
            ],
        },
    )


# --- Supporting Component: PWA & Offline Learning Sync ---


def pwa_manifest(request):
    manifest = {
        "name": "MEDVED Medical Education",
        "short_name": "MEDVED",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#fbfdfc",
        "theme_color": "#007e75",
        "icons": [
            {
                "src": "/static/learning/mark.svg",
                "sizes": "any",
                "type": "image/svg+xml",
            }
        ],
    }
    return JsonResponse(manifest, content_type="application/manifest+json")


def service_worker(request):
    js = """
const SHELL_CACHE = 'medved-shell-v2';
const OFFLINE_CACHE = 'medved-offline-lessons-v1';
const SHELL_ASSETS = [
  '/static/learning/site.css',
  '/static/learning/platform.css',
  '/static/learning/mark.svg',
  '/static/learning/offline.js',
  '/offline/'
];
const PRIVATE_PREFIXES = ['/dashboard/', '/results/', '/reports/', '/account/', '/admin/', '/assistant/', '/api/'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(SHELL_CACHE).then((cache) => cache.addAll(SHELL_ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys
          .filter((k) => k.startsWith('medved-shell-') && k !== SHELL_CACHE)
          .map((k) => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  if (PRIVATE_PREFIXES.some((prefix) => url.pathname.startsWith(prefix))) {
    return;
  }

  if (url.pathname.startsWith('/static/')) {
    const isCodeAsset = url.pathname.endsWith('.css') || url.pathname.endsWith('.js');
    if (isCodeAsset) {
      event.respondWith(
        fetch(req)
          .then((res) => {
            if (res.ok) {
              const copy = res.clone();
              caches.open(SHELL_CACHE).then((c) => c.put(req, copy));
            }
            return res;
          })
          .catch(() => caches.match(req))
      );
      return;
    }
    event.respondWith(
      caches.match(req).then((cached) => cached || fetch(req).then((res) => {
        if (res.ok) {
          const copy = res.clone();
          caches.open(SHELL_CACHE).then((c) => c.put(req, copy));
        }
        return res;
      }))
    );
    return;
  }

  if (req.mode === 'navigate') {
    event.respondWith(
      fetch(req).catch(async () => {
        const offlineMatch = await caches.open(OFFLINE_CACHE).then((c) => c.match(req));
        if (offlineMatch) return offlineMatch;
        return caches.match('/offline/');
      })
    );
  }
});
""".strip()
    resp = HttpResponse(js, content_type="application/javascript")
    resp["Service-Worker-Allowed"] = "/"
    return resp


def offline_view(request):
    return render(request, "learning/offline.html")


@login_required
@require_POST
def api_offline_sync(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON payload."}, status=400)

    items = payload.get("items")
    if not isinstance(items, list):
        return JsonResponse({"error": "Expected items list."}, status=400)

    synced = []
    skipped = []
    for item in items[:50]:
        lesson_id = item.get("lesson_id")
        completed = bool(item.get("completed", True))
        client_ts = parse_datetime(str(item.get("client_timestamp", "")))
        lesson = Lesson.objects.filter(pk=lesson_id, published=True).first()
        if not lesson or not lesson.course.students.filter(pk=request.user.pk).exists():
            skipped.append({"lesson_id": lesson_id, "reason": "not_enrolled"})
            continue

        with transaction.atomic():
            prog, created = LessonProgress.objects.get_or_create(
                student=request.user,
                lesson=lesson,
                defaults={
                    "completed": completed,
                    "completed_at": timezone.now() if completed else None,
                },
            )
            if not created:
                if client_ts and prog.last_viewed and client_ts < prog.last_viewed:
                    skipped.append({"lesson_id": lesson_id, "reason": "stale_event"})
                    continue
                prog.completed = completed
                prog.completed_at = timezone.now() if completed else None
                prog.save(update_fields=["completed", "completed_at", "last_viewed"])
            synced.append({"lesson_id": lesson_id, "completed": prog.completed})

    return JsonResponse({"synced": synced, "skipped": skipped})
