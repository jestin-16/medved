"""Leitner 5-box spaced-repetition revision queue service (MBBS-047).

Schedule (days):
  Box 1 -> 1 day
  Box 2 -> 3 days
  Box 3 -> 7 days
  Box 4 -> 14 days
  Box 5 -> 30 days

Rules:
- Only real assessed quiz `Attempt` submissions create/update cards.
- Incorrect answers reset the card to Box 1 (due in 1 day).
- Correct answers advance an existing card by +1 box (capped at 5).
- Duplicate processing of the same (attempt_id, question_id) token is a no-op.
"""

from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from ..models import Question, RevisionCardState
from .access import accessible_lessons_qs

LEITNER_INTERVALS_DAYS = {
    1: 1,
    2: 3,
    3: 7,
    4: 14,
    5: 30,
}


def compute_next_box_and_due(current_box, passed, *, now=None):
    ref_now = now or timezone.now()
    if passed:
        new_box = min(5, max(1, int(current_box or 1)) + 1)
        result = RevisionCardState.RESULT_CORRECT
    else:
        new_box = 1
        result = RevisionCardState.RESULT_INCORRECT
    next_due = ref_now + timedelta(days=LEITNER_INTERVALS_DAYS[new_box])
    return new_box, result, next_due


@transaction.atomic
def record_revision_outcome(student, question_id, passed, *, attempt_id=None, token="", now=None):
    """Update a student's Leitner card idempotently for one assessed answer."""
    if not student or not student.is_authenticated or not question_id:
        return None
    if not Question.objects.filter(pk=question_id).exists():
        return None

    ref_now = now or timezone.now()
    event_token = str(token or (f"attempt:{attempt_id}:q:{question_id}" if attempt_id else ""))

    card = (
        RevisionCardState.objects.select_for_update()
        .filter(student=student, question_id=question_id)
        .first()
    )
    if card is None:
        # Only create a revision queue card for missed questions on first encounter.
        if passed:
            return None
        due = ref_now + timedelta(days=LEITNER_INTERVALS_DAYS[1])
        return RevisionCardState.objects.create(
            student=student,
            question_id=question_id,
            box=1,
            next_due_at=due,
            last_result=RevisionCardState.RESULT_INCORRECT,
            last_attempt_id=attempt_id,
            last_answer_token=event_token,
        )

    if event_token and card.last_answer_token == event_token:
        return card

    new_box, result, next_due = compute_next_box_and_due(card.box, passed, now=ref_now)
    card.box = new_box
    card.last_result = result
    card.next_due_at = next_due
    if attempt_id is not None:
        card.last_attempt_id = attempt_id
    if event_token:
        card.last_answer_token = event_token
    card.save(
        update_fields=[
            "box",
            "last_result",
            "next_due_at",
            "last_attempt_id",
            "last_answer_token",
            "updated",
        ]
    )
    return card


def record_attempt_revision_outcomes(attempt, *, now=None):
    """Sync all assessed answers in an Attempt into the learner's revision queue."""
    if not attempt or not isinstance(attempt.answers, list):
        return []
    ref_now = now or timezone.now()
    updated = []
    for entry in attempt.answers:
        if not isinstance(entry, dict):
            continue
        qid = entry.get("question_id")
        if not qid:
            continue
        card = record_revision_outcome(
            attempt.student,
            qid,
            bool(entry.get("passed")),
            attempt_id=attempt.pk,
            token=f"attempt:{attempt.pk}:q:{qid}",
            now=ref_now,
        )
        if card is not None:
            updated.append(card)
    return updated


def due_revision_cards(student, *, now=None, limit=15):
    """Return due revision cards strictly restricted to lessons the learner can still access."""
    if not student or not student.is_authenticated:
        return []
    ref_now = now or timezone.now()
    accessible_lessons = accessible_lessons_qs(student)
    return list(
        RevisionCardState.objects.select_related("question", "question__lesson")
        .prefetch_related("question__competencies__edition")
        .filter(
            student=student,
            next_due_at__lte=ref_now,
            question__lesson__in=accessible_lessons,
        )
        .order_by("next_due_at", "box", "pk")[:limit]
    )
