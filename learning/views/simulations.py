"""Virtual simulation browsing, play, preview, debrief, authoring, archiving and restore views."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from ..forms import SimulationChoiceForm, SimulationForm, SimulationStepForm
from ..models import SimulationAttempt, SimulationStep
from ..roles import is_admin_user, is_faculty_user
from ..services.access import (
    accessible_simulations_qs,
    can_view_simulation_attempt,
    faculty_choice_or_404,
    faculty_simulation_or_404,
    faculty_step_or_404,
)
from ..services.scoring import validate_and_score_simulation
from ..services.simulations import (
    advance_authenticated_attempt,
    advance_guest_state,
    archive_simulation,
    bump_simulation_version,
    can_permanently_delete_simulation,
    get_or_create_active_attempt,
    get_ordered_steps_and_score,
    new_guest_state,
    resolve_in_progress_step,
    restore_simulation,
    start_fresh_authenticated_attempt,
)


def simulations(request):
    discipline = request.GET.get("discipline", "").strip()
    mode = request.GET.get("mode", "").strip()
    qs = accessible_simulations_qs(request.user, include_archived=False).prefetch_related(
        "steps"
    )
    if discipline:
        qs = qs.filter(discipline=discipline)
    if mode:
        qs = qs.filter(mode=mode)
    user_attempts = {}
    if request.user.is_authenticated:
        for att in request.user.simulation_attempts.select_related("simulation").exclude(
            is_abandoned=True
        ):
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


def _get_simulation_for_view(request, pk):
    """Allow faculty previewing drafts/archived simulations via ?preview=1."""
    if request.GET.get("preview") == "1" and is_faculty_user(request.user):
        return faculty_simulation_or_404(request.user, pk), True
    sim = get_object_or_404(
        accessible_simulations_qs(request.user, include_archived=False).prefetch_related(
            "steps__choices"
        ),
        pk=pk,
    )
    return sim, False


def simulation_detail(request, pk):
    sim, is_preview = _get_simulation_for_view(request, pk)
    steps, validation = get_ordered_steps_and_score(sim)
    attempts = (
        list(sim.attempts.filter(student=request.user).exclude(is_abandoned=True)[:10])
        if request.user.is_authenticated and not is_preview
        else []
    )
    return render(
        request,
        "learning/simulation_detail.html",
        {
            "sim": sim,
            "is_preview": is_preview,
            "steps_count": len(steps),
            "competencies": sim.competencies.filter(is_active=True).select_related("edition"),
            "max_score": validation.max_score,
            "validation": validation,
            "attempts": attempts,
        },
    )


@require_http_methods(["GET", "POST"])
def simulation_play(request, pk):
    is_preview = (
        request.GET.get("preview") == "1" or request.POST.get("preview") == "1"
    ) and is_faculty_user(request.user)
    if is_preview:
        sim = faculty_simulation_or_404(request.user, pk)
    else:
        sim = get_object_or_404(
            accessible_simulations_qs(request.user, include_archived=False),
            pk=pk,
        )

    steps, validation = get_ordered_steps_and_score(sim)
    if not steps:
        messages.info(request, "This simulation has no steps yet.")
        target = reverse("simulation_detail", args=[sim.pk])
        return redirect(f"{target}?preview=1" if is_preview else target)

    first_step = steps[0]
    max_score = validation.max_score
    play_url = reverse("simulation_play", args=[sim.pk])
    if is_preview:
        play_url = f"{play_url}?preview=1"

    # Authenticated non-preview mode persists SimulationAttempt records
    if request.user.is_authenticated and not is_preview:
        if request.method == "POST" and request.POST.get("restart") == "1":
            start_fresh_authenticated_attempt(request.user, sim, first_step, max_score)
            return redirect(play_url)

        expected_attempt_id = request.POST.get("attempt_id") if request.method == "POST" else None
        if expected_attempt_id and request.POST.get("choice_id"):
            try:
                target_attempt = SimulationAttempt.objects.get(
                    pk=int(expected_attempt_id),
                    student=request.user,
                    simulation=sim,
                )
            except (ValueError, SimulationAttempt.DoesNotExist):
                return redirect(play_url)
            if target_attempt.completed:
                return redirect("simulation_attempt_detail", pk=target_attempt.pk)
            if target_attempt.is_abandoned:
                messages.info(
                    request, "That earlier attempt was restarted. Continue with your current attempt."
                )
                return redirect(play_url)
            attempt = target_attempt
        else:
            attempt = get_or_create_active_attempt(request.user, sim, first_step, max_score)

        current_step, step_stale = resolve_in_progress_step(
            attempt.current_step_id, sim, steps
        )
        content_updated = attempt.content_version != sim.content_version

        if request.method == "POST" and request.POST.get("choice_id"):
            if step_stale or current_step is None:
                messages.warning(
                    request,
                    "This scenario was updated while your attempt was in progress. Start a fresh attempt to continue.",
                )
                return redirect(play_url)
            result = advance_authenticated_attempt(
                attempt.pk,
                sim,
                request.POST.get("choice_id"),
                expected_step_id=request.POST.get("expected_step_id"),
                expected_seq=request.POST.get("expected_seq"),
            )
            status = result["status"]
            if status == "completed":
                return redirect("simulation_attempt_detail", pk=result["attempt"].pk)
            if status == "invalid_choice":
                messages.error(request, "Select a valid choice for the current step.")
            elif status == "content_changed":
                messages.warning(
                    request,
                    "This scenario was updated. Please start a fresh attempt.",
                )
            return redirect(play_url)

        if step_stale or current_step is None:
            return render(
                request,
                "learning/simulation_play.html",
                {
                    "sim": sim,
                    "step": current_step,
                    "choices": [],
                    "history": attempt.history,
                    "score": attempt.score,
                    "max_score": attempt.max_score,
                    "stale_attempt": True,
                    "content_updated": True,
                    "is_preview": False,
                    "attempt_id": attempt.pk,
                    "step_seq": len(attempt.history),
                },
            )

        return render(
            request,
            "learning/simulation_play.html",
            {
                "sim": sim,
                "step": current_step,
                "choices": list(current_step.choices.all()),
                "history": attempt.history,
                "score": attempt.score,
                "max_score": attempt.max_score,
                "stale_attempt": False,
                "content_updated": content_updated,
                "is_preview": False,
                "attempt_id": attempt.pk,
                "step_seq": len(attempt.history),
            },
        )

    # Guest mode or Faculty preview mode (uses isolated session state; never writes student history)
    session_key = f"sim_preview_{sim.pk}" if is_preview else f"sim_{sim.pk}"
    state = request.session.get(session_key)
    if request.method == "POST" and request.POST.get("restart") == "1":
        state = None
    if not state:
        state = new_guest_state(sim, first_step, max_score)
        request.session[session_key] = state
        request.session.modified = True

    current_step, step_stale = resolve_in_progress_step(state.get("step_id"), sim, steps)
    content_updated = state.get("content_version") != sim.content_version

    if request.method == "POST" and request.POST.get("choice_id"):
        if state.get("completed"):
            return redirect(play_url)
        if step_stale or current_step is None:
            messages.warning(
                request,
                "This scenario was updated. Please restart to play the latest version.",
            )
            return redirect(play_url)
        status, state = advance_guest_state(
            state,
            sim,
            current_step,
            request.POST.get("choice_id"),
            expected_step_id=request.POST.get("expected_step_id"),
            expected_seq=request.POST.get("expected_seq"),
            expected_token=request.POST.get("attempt_token"),
        )
        request.session[session_key] = state
        request.session.modified = True
        if status == "invalid_choice":
            messages.error(request, "Select a valid choice for the current step.")
        return redirect(play_url)

    if state.get("completed"):
        return render(
            request,
            "learning/simulation_result.html",
            {
                "sim": sim,
                "history": state["history"],
                "score": state["score"],
                "max_score": state["max_score"],
                "saved": False,
                "is_preview": is_preview,
            },
        )

    return render(
        request,
        "learning/simulation_play.html",
        {
            "sim": sim,
            "step": current_step,
            "choices": [] if (step_stale or current_step is None) else list(current_step.choices.all()),
            "history": state["history"],
            "score": state["score"],
            "max_score": state["max_score"],
            "stale_attempt": step_stale or current_step is None,
            "content_updated": content_updated,
            "is_preview": is_preview,
            "attempt_token": state.get("attempt_token", ""),
            "step_seq": len(state["history"]),
        },
    )


@login_required
def simulation_attempt_detail(request, pk):
    attempt = get_object_or_404(
        SimulationAttempt.objects.select_related("simulation", "simulation__course"),
        pk=pk,
    )
    if not can_view_simulation_attempt(request.user, attempt):
        raise Http404
    return render(
        request,
        "learning/simulation_result.html",
        {
            "sim": attempt.simulation,
            "sim_title": attempt.simulation_title_snapshot or attempt.simulation.title,
            "attempt": attempt,
            "history": attempt.history,
            "score": attempt.score,
            "max_score": attempt.max_score,
            "saved": True,
        },
    )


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
        with transaction.atomic():
            sim.save()
            form.save_m2m()
        messages.success(request, f"Simulation '{sim.title}' created as a draft. Add steps and a terminal outcome before publishing.")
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
    sim = faculty_simulation_or_404(request.user, pk)
    sim_form = SimulationForm(
        request.POST
        if request.method == "POST" and request.POST.get("form_kind") == "sim"
        else None,
        instance=sim,
        user=request.user,
        lock_course=True,
    )
    step_form = SimulationStepForm(
        request.POST
        if request.method == "POST" and request.POST.get("form_kind") == "step"
        else None,
    )
    choice_form = SimulationChoiceForm(
        request.POST
        if request.method == "POST" and request.POST.get("form_kind") == "choice"
        else None,
        simulation=sim,
    )

    if request.method == "POST":
        kind = request.POST.get("form_kind")
        if kind == "sim" and sim_form.is_valid():
            updated = sim_form.save(commit=False)
            updated.course = sim.course
            updated.public_sample = sim.public_sample
            with transaction.atomic():
                updated.save()
                sim_form.save_m2m()
            messages.success(request, "Simulation settings saved.")
            return redirect("faculty_simulation_edit", pk=sim.pk)
        if kind == "step" and step_form.is_valid():
            step = step_form.save(commit=False)
            step.simulation = sim
            step.save()
            bump_simulation_version(sim.pk)
            messages.success(request, f"Added step '{step.title}'.")
            return redirect("faculty_simulation_edit", pk=sim.pk)
        if kind == "choice" and choice_form.is_valid():
            step = get_object_or_404(
                SimulationStep, pk=request.POST.get("step_id"), simulation=sim
            )
            choice = choice_form.save(commit=False)
            choice.step = step
            choice.save()
            bump_simulation_version(sim.pk)
            messages.success(request, f"Added choice to '{step.title}'.")
            return redirect("faculty_simulation_edit", pk=sim.pk)

    steps = list(
        sim.steps.prefetch_related("choices__next_step").order_by("step_order", "pk")
    )
    validation = validate_and_score_simulation(sim, steps=steps)
    attempt_count = sim.attempts.count()
    in_progress_count = sim.attempts.filter(completed=False, is_abandoned=False).count()

    return render(
        request,
        "learning/faculty_simulation_edit.html",
        {
            "sim": sim,
            "sim_form": sim_form,
            "step_form": step_form,
            "choice_form": choice_form,
            "steps": steps,
            "validation": validation,
            "attempt_count": attempt_count,
            "in_progress_count": in_progress_count,
            "can_delete": attempt_count == 0,
        },
    )


@login_required
@require_POST
def faculty_simulation_archive(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    sim = faculty_simulation_or_404(request.user, pk)
    attempt_count = sim.attempts.count()
    if archive_simulation(sim, request.user):
        messages.success(
            request,
            f"Simulation '{sim.title}' archived. {attempt_count} historical attempt record(s) remain preserved.",
        )
    else:
        messages.info(request, f"Simulation '{sim.title}' is already archived.")
    return redirect("faculty_dashboard")


@login_required
@require_POST
def faculty_simulation_restore(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    sim = faculty_simulation_or_404(request.user, pk)
    if restore_simulation(sim):
        messages.success(request, f"Simulation '{sim.title}' restored.")
    else:
        messages.info(request, f"Simulation '{sim.title}' is already active.")
    return redirect("faculty_simulation_edit", pk=sim.pk)


@login_required
@require_POST
def faculty_simulation_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    sim = faculty_simulation_or_404(request.user, pk)
    allowed, attempt_count = can_permanently_delete_simulation(sim)
    if not allowed:
        messages.error(
            request,
            f"Cannot permanently delete '{sim.title}' because {attempt_count} student attempt(s) exist. Archive it instead to preserve learning history.",
        )
        return redirect("faculty_simulation_edit", pk=sim.pk)
    title = sim.title
    try:
        sim.delete()
    except ProtectedError:
        messages.error(
            request,
            f"Cannot permanently delete '{title}' because student attempts are linked to it. Archive it instead.",
        )
        return redirect("faculty_simulation_edit", pk=sim.pk)
    messages.success(request, f"Unused simulation '{title}' permanently deleted.")
    return redirect("faculty_dashboard")


@login_required
@require_http_methods(["GET", "POST"])
def faculty_simulation_step_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    step = faculty_step_or_404(request.user, pk)
    form = SimulationStepForm(
        request.POST if request.method == "POST" else None, instance=step
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.simulation = step.simulation
        updated.save()
        bump_simulation_version(step.simulation_id)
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
    step = faculty_step_or_404(request.user, pk)
    sim_id = step.simulation_id
    title = step.title
    step.delete()
    bump_simulation_version(sim_id)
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
    choice = faculty_choice_or_404(request.user, pk)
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
        bump_simulation_version(sim.pk)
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
    choice = faculty_choice_or_404(request.user, pk)
    sim_id = choice.step.simulation_id
    label = choice.label
    choice.delete()
    bump_simulation_version(sim_id)
    messages.success(request, f"Deleted choice '{label}'.")
    return redirect("faculty_simulation_edit", pk=sim_id)
