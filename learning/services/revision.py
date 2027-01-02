"""Leitner 5-box spaced-repetition revision queue service (MBBS-047).

Schedule (days):
  Box 1 -> 1 day
  Box 2 -> 3 days
  Box 3 -> 7 days
  Box 4 -> 14 days
  Box 5 -> 30 days

Rules:
- Only genuine assessed quiz `Attempt` submissions create new revision cards
  (via `record_attempt_revision_outcomes` / `record_revision_outcome`).
- Learner review submissions MUST go through `submit_revision_review`, which
  never creates a card and only consumes the learner's existing, currently due
  card matching the displayed question version and server-side review state.
- Incorrect answers reset the card to Box 1 (due in 1 day).
- Correct answers advance an existing card by +1 box (capped at 5).
- Idempotency guarantee for assessed Attempts: repeating the same
  `attempt:<id>:q:<question_id>` token OR the same `last_attempt_id` is a
  no-op, protecting against reprocessing the latest attempt even after a
  subsequent manual review overwrote `last_answer_token`. Legitimate quiz
  retakes receive a new `Attempt.pk` and update the card normally. (Older
  superseded attempt IDs prior to a newer attempt are not tracked in a
  separate history table.)
"""

from datetime import datetime, timedelta, timezone as dt_timezone
import hmac

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from ..models import Question, RevisionCardState
from .access import accessible_lessons_qs
from .assessments import evaluate_question_answer, public_hotspot_payload

LEITNER_INTERVALS_DAYS = {
    1: 1,
    2: 3,
    3: 7,
    4: 14,
    5: 30,
}

_EPOCH_UTC = datetime(1970, 1, 1, tzinfo=dt_timezone.utc)


def _normalize_now(now=None):
    ref = now if now is not None else timezone.now()
    if timezone.is_naive(ref):
        ref = timezone.make_aware(ref, timezone.get_current_timezone())
    return ref.astimezone(dt_timezone.utc)


def _dt_micros(dt):
    return (_normalize_now(dt) - _EPOCH_UTC) // timedelta(microseconds=1)


def make_review_token(card):
    """Build the server-expected review token from the current locked card state."""
    return (
        f"rev:{card.pk}:{card.question_id}:{card.question.version}:"
        f"{card.box}:{_dt_micros(card.next_due_at)}:{_dt_micros(card.updated)}"
    )


def compute_next_box_and_due(current_box, passed, *, now=None):
    ref_now = _normalize_now(now)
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

    ref_now = _normalize_now(now)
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
    if attempt_id is not None and card.last_attempt_id == attempt_id:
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
    ref_now = _normalize_now(now)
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


@transaction.atomic
def submit_revision_review(
    student,
    *,
    card_id,
    question_id,
    question_version,
    review_token,
    raw_answer,
    now=None,
):
    """Atomically consume one due revision card for the signed-in learner.

    Never creates a new card. Rejects stale tokens, duplicate/concurrent
    submissions, future cards, version mismatches, revoked access, and
    malformed inputs without mutating state or disclosing feedback.
    """
    if not student or not student.is_authenticated:
        return {"status": "forbidden", "card": None, "snapshot": None}

    try:
        card_pk = int(card_id)
        q_pk = int(question_id)
        q_ver = int(question_version)
    except (TypeError, ValueError):
        return {"status": "invalid", "card": None, "snapshot": None}
    if card_pk <= 0 or q_pk <= 0 or q_ver <= 0:
        return {"status": "invalid", "card": None, "snapshot": None}

    token = str(review_token or "").strip()
    if not token:
        return {"status": "stale", "card": None, "snapshot": None}

    ref_now = _normalize_now(now)
    card = (
        RevisionCardState.objects.select_for_update(of=("self",))
        .select_related("question", "question__lesson")
        .filter(pk=card_pk, student=student, question_id=q_pk)
        .first()
    )
    if card is None:
        return {"status": "not_found", "card": None, "snapshot": None}

    if not accessible_lessons_qs(student).filter(pk=card.question.lesson_id).exists():
        return {"status": "forbidden", "card": None, "snapshot": None}

    if _normalize_now(card.next_due_at) > ref_now:
        return {"status": "not_due", "card": card, "snapshot": None}

    if card.question.version != q_ver:
        return {"status": "version_changed", "card": card, "snapshot": None}

    expected_token = make_review_token(card)
    if not hmac.compare_digest(expected_token, token):
        return {"status": "stale", "card": card, "snapshot": None}

    # Validate answer format before mutating card state.
    question = card.question
    if question.question_type == Question.TYPE_STRUCTURED:
        if not str(raw_answer or "").strip():
            return {"status": "invalid_answer", "card": card, "snapshot": None, "error": "Enter your answer before submitting."}
    elif question.question_type == Question.TYPE_HOTSPOT:
        valid_ids = {s["id"] for s in public_hotspot_payload(question)["spots"]}
        selected = str(raw_answer or "").strip()
        if not selected or selected not in valid_ids:
            return {"status": "invalid_answer", "card": card, "snapshot": None, "error": "Select one of the listed markers before submitting."}

    try:
        snapshot = evaluate_question_answer(question, raw_answer)
    except ValidationError as exc:
        return {"status": "invalid_answer", "card": card, "snapshot": None, "error": exc.messages[0]}

    previous_box = card.box
    new_box, result, next_due = compute_next_box_and_due(
        previous_box, snapshot["passed"], now=ref_now
    )
    card.box = new_box
    card.last_result = result
    card.next_due_at = next_due
    card.last_answer_token = expected_token
    card.save(
        update_fields=[
            "box",
            "last_result",
            "next_due_at",
            "last_answer_token",
            "updated",
        ]
    )
    return {
        "status": "recorded",
        "card": card,
        "snapshot": snapshot,
        "previous_box": previous_box,
        "new_box": new_box,
        "next_due_at": next_due,
    }


def due_revision_cards_qs(student, *, now=None, exclude_ids=None):
    """Queryset of due revision cards strictly restricted to accessible lessons."""
    if not student or not student.is_authenticated:
        return RevisionCardState.objects.none()
    ref_now = _normalize_now(now)
    accessible_lessons = accessible_lessons_qs(student)
    qs = (
        RevisionCardState.objects.select_related("question", "question__lesson")
        .prefetch_related("question__competencies__edition")
        .filter(
            student=student,
            next_due_at__lte=ref_now,
            question__lesson__in=accessible_lessons,
        )
        .order_by("next_due_at", "box", "pk")
    )
    if exclude_ids:
        qs = qs.exclude(pk__in=exclude_ids)
    return qs


def due_revision_cards(student, *, now=None, limit=15, exclude_ids=None):
    """Return due revision cards strictly restricted to lessons the learner can still access."""
    return list(
        due_revision_cards_qs(student, now=now, exclude_ids=exclude_ids)[:limit]
    )
