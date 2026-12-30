"""Simulation lifecycle, archiving, attempt protection, and safe play progression."""

import secrets

from django.db import transaction
from django.db.models import F
from django.utils import timezone

from ..models import Simulation, SimulationAttempt, SimulationChoice, SimulationStep
from .scoring import validate_and_score_simulation


def bump_simulation_version(simulation_id):
    """Atomically increment simulation content_version after structural edits."""
    Simulation.objects.filter(pk=simulation_id).update(
        content_version=F("content_version") + 1
    )


def archive_simulation(sim, actor):
    """Archive a simulation without deleting or altering student attempt records."""
    with transaction.atomic():
        locked = Simulation.objects.select_for_update().get(pk=sim.pk)
        if locked.is_archived:
            return False
        locked.is_archived = True
        locked.archived_at = timezone.now()
        locked.archived_by = actor
        locked.save(update_fields=["is_archived", "archived_at", "archived_by"])
    return True


def restore_simulation(sim):
    """Restore an archived simulation back to its draft/published state."""
    with transaction.atomic():
        locked = Simulation.objects.select_for_update().get(pk=sim.pk)
        if not locked.is_archived:
            return False
        locked.is_archived = False
        locked.archived_at = None
        locked.archived_by = None
        locked.save(update_fields=["is_archived", "archived_at", "archived_by"])
    return True


def can_permanently_delete_simulation(sim):
    """Return (allowed, attempt_count). Only unused drafts/records with 0 attempts may be deleted."""
    attempt_count = sim.attempts.count()
    return attempt_count == 0, attempt_count


def _choice_history_entry(step, choice):
    return {
        "step_id": step.pk,
        "step_title": step.title,
        "choice_id": choice.pk,
        "choice_label": choice.label,
        "is_optimal": choice.is_optimal,
        "points": choice.points,
        "feedback": choice.feedback,
    }


def _outcome_history_entry(next_step, is_optimal):
    return {
        "step_id": next_step.pk,
        "step_title": next_step.title,
        "choice_label": "Outcome reached",
        "is_optimal": is_optimal,
        "points": 0,
        "feedback": next_step.prompt,
    }


def get_ordered_steps_and_score(sim):
    steps = list(
        sim.steps.prefetch_related("choices__next_step").order_by("step_order", "pk")
    )
    validation = validate_and_score_simulation(sim, steps=steps)
    return steps, validation


def start_fresh_authenticated_attempt(user, sim, first_step, max_score):
    """Abandon any prior active attempts for this user/sim and create a clean attempt."""
    now = timezone.now()
    with transaction.atomic():
        SimulationAttempt.objects.filter(
            student=user,
            simulation=sim,
            completed=False,
            is_abandoned=False,
        ).update(is_abandoned=True, abandoned_at=now)
        return SimulationAttempt.objects.create(
            student=user,
            simulation=sim,
            simulation_title_snapshot=sim.title,
            content_version=sim.content_version,
            current_step=first_step,
            max_score=max_score,
            history=[],
        )


def get_or_create_active_attempt(user, sim, first_step, max_score):
    attempt = (
        SimulationAttempt.objects.filter(
            student=user,
            simulation=sim,
            completed=False,
            is_abandoned=False,
        )
        .select_related("current_step")
        .first()
    )
    if attempt is None:
        attempt = SimulationAttempt.objects.create(
            student=user,
            simulation=sim,
            simulation_title_snapshot=sim.title,
            content_version=sim.content_version,
            current_step=first_step,
            max_score=max_score,
            history=[],
        )
    return attempt


def advance_authenticated_attempt(attempt_id, sim, choice_id, expected_step_id=None, expected_seq=None):
    """Advance an authenticated attempt safely with row locking and duplicate-submit protection.

    Returns dict(status, attempt) where status is one of:
    'continued', 'completed', 'duplicate', 'invalid_choice', 'content_changed'.
    """
    with transaction.atomic():
        attempt = (
            SimulationAttempt.objects.select_for_update(of=("self",))
            .select_related("current_step")
            .get(pk=attempt_id)
        )
        if attempt.completed or attempt.is_abandoned:
            return {"status": "duplicate", "attempt": attempt}

        current_step = attempt.current_step
        if current_step is None or current_step.simulation_id != sim.pk:
            return {"status": "content_changed", "attempt": attempt}

        if expected_step_id is not None and str(expected_step_id) != str(current_step.pk):
            return {"status": "duplicate", "attempt": attempt}

        history = list(attempt.history)
        if expected_seq is not None and str(expected_seq) != str(len(history)):
            return {"status": "duplicate", "attempt": attempt}

        choice = (
            SimulationChoice.objects.select_related("next_step")
            .filter(pk=choice_id, step=current_step)
            .first()
        )
        if choice is None:
            # Check if this choice belongs to another step in this simulation (e.g., stale double-click)
            other_step_choice = SimulationChoice.objects.filter(
                pk=choice_id, step__simulation=sim
            ).exists()
            return {
                "status": "duplicate" if other_step_choice else "invalid_choice",
                "attempt": attempt,
            }

        history.append(_choice_history_entry(current_step, choice))
        attempt.history = history
        attempt.score = attempt.score + choice.points

        # Only follow destinations belonging to this simulation
        next_step = choice.next_step
        if next_step is not None and next_step.simulation_id != sim.pk:
            next_step = None

        if next_step is not None and not next_step.is_terminal:
            attempt.current_step = next_step
            attempt.save(update_fields=["history", "score", "current_step"])
            return {"status": "continued", "attempt": attempt}

        if next_step is not None and next_step.is_terminal:
            history.append(_outcome_history_entry(next_step, choice.is_optimal))
            attempt.history = history
            attempt.current_step = next_step
        else:
            attempt.current_step = None
        attempt.completed = True
        attempt.completed_at = timezone.now()
        attempt.save(
            update_fields=[
                "history",
                "score",
                "current_step",
                "completed",
                "completed_at",
            ]
        )
        return {"status": "completed", "attempt": attempt}


def new_guest_state(sim, first_step, max_score):
    return {
        "attempt_token": secrets.token_hex(8),
        "content_version": sim.content_version,
        "step_id": first_step.pk,
        "history": [],
        "score": 0,
        "max_score": max_score,
        "completed": False,
    }


def advance_guest_state(state, sim, current_step, choice_id, expected_step_id=None, expected_seq=None, expected_token=None):
    """Advance guest session simulation state using the same scoring rules as authenticated users."""
    if state.get("completed"):
        return "duplicate", state
    if expected_token and state.get("attempt_token") and expected_token != state.get("attempt_token"):
        return "duplicate", state
    if expected_step_id is not None and str(expected_step_id) != str(current_step.pk):
        return "duplicate", state
    history = list(state.get("history", []))
    if expected_seq is not None and str(expected_seq) != str(len(history)):
        return "duplicate", state

    choice = (
        SimulationChoice.objects.select_related("next_step")
        .filter(pk=choice_id, step=current_step)
        .first()
    )
    if choice is None:
        other_step_choice = SimulationChoice.objects.filter(
            pk=choice_id, step__simulation=sim
        ).exists()
        return ("duplicate" if other_step_choice else "invalid_choice"), state

    history.append(_choice_history_entry(current_step, choice))
    state["history"] = history
    state["score"] = int(state.get("score", 0)) + choice.points

    next_step = choice.next_step
    if next_step is not None and next_step.simulation_id != sim.pk:
        next_step = None

    if next_step is not None and not next_step.is_terminal:
        state["step_id"] = next_step.pk
        return "continued", state

    if next_step is not None and next_step.is_terminal:
        history.append(_outcome_history_entry(next_step, choice.is_optimal))
        state["history"] = history
        state["step_id"] = next_step.pk
    state["completed"] = True
    return "completed", state


def resolve_in_progress_step(attempt_step_id, sim, steps):
    """Return (step, stale_missing) safely when resuming after simulation edits."""
    step_map = {s.pk: s for s in steps}
    step = step_map.get(attempt_step_id)
    if step is None:
        return None, True
    if step.is_terminal:
        return step, True
    if not step.choices.all():
        return step, True
    return step, False
