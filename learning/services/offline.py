"""Account-scoped offline progress synchronization with idempotency and quiz gating."""

import datetime

from django.db import IntegrityError, transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from ..models import Attempt, Lesson, LessonProgress, OfflineSyncEvent

MAX_SYNC_BATCH_SIZE = 50


def _normalize_timestamp(raw):
    if not raw:
        return None
    dt = parse_datetime(str(raw))
    if dt is None:
        return None
    if timezone.is_naive(dt):
        return timezone.make_aware(dt, datetime.timezone.utc)
    return dt


def _clean_event_id(raw):
    if raw is None:
        return ""
    val = str(raw).strip()
    return val[:80] if val else ""


def process_offline_sync_batch(user, items):
    """Synchronize up to 50 offline progress items safely and idempotently.

    Each returned item carries `client_event_id` (when supplied) so the client
    only removes acknowledged items from its queue.
    """
    batch = items[:MAX_SYNC_BATCH_SIZE]
    synced = []
    skipped = []
    failed = []

    for item in batch:
        if not isinstance(item, dict):
            skipped.append({"lesson_id": None, "reason": "invalid_item", "status": "skipped"})
            continue

        event_id = _clean_event_id(item.get("client_event_id"))
        raw_lesson_id = item.get("lesson_id")
        try:
            lesson_id = int(raw_lesson_id)
        except (TypeError, ValueError):
            skipped.append(
                {
                    "client_event_id": event_id,
                    "lesson_id": raw_lesson_id,
                    "reason": "invalid_lesson",
                    "status": "skipped",
                }
            )
            continue

        completed = bool(item.get("completed", True))
        client_ts = _normalize_timestamp(item.get("client_timestamp"))

        try:
            # Duplicate-event guard before touching progress
            if event_id and OfflineSyncEvent.objects.filter(
                user=user, client_event_id=event_id
            ).exists():
                skipped.append(
                    {
                        "client_event_id": event_id,
                        "lesson_id": lesson_id,
                        "reason": "duplicate_event",
                        "status": "skipped",
                    }
                )
                continue

            lesson = (
                Lesson.objects.select_related("course")
                .filter(pk=lesson_id, published=True)
                .first()
            )
            if not lesson:
                skipped.append(
                    {
                        "client_event_id": event_id,
                        "lesson_id": lesson_id,
                        "reason": "lesson_unavailable",
                        "status": "skipped",
                    }
                )
                continue

            if not lesson.course.students.filter(pk=user.pk).exists():
                skipped.append(
                    {
                        "client_event_id": event_id,
                        "lesson_id": lesson_id,
                        "reason": "not_enrolled",
                        "status": "skipped",
                    }
                )
                continue

            # Prevent offline completion from bypassing required graded assessments
            if completed and lesson.questions.exists():
                has_attempt = Attempt.objects.filter(student=user, lesson=lesson).exists()
                if not has_attempt:
                    if event_id:
                        OfflineSyncEvent.objects.get_or_create(
                            user=user,
                            client_event_id=event_id,
                            defaults={
                                "lesson": lesson,
                                "completed": completed,
                                "client_timestamp": client_ts,
                                "status": OfflineSyncEvent.STATUS_SKIPPED,
                            },
                        )
                    skipped.append(
                        {
                            "client_event_id": event_id,
                            "lesson_id": lesson_id,
                            "reason": "quiz_required",
                            "status": "skipped",
                        }
                    )
                    continue

            now = timezone.now()
            with transaction.atomic():
                if event_id:
                    _, event_created = OfflineSyncEvent.objects.get_or_create(
                        user=user,
                        client_event_id=event_id,
                        defaults={
                            "lesson": lesson,
                            "completed": completed,
                            "client_timestamp": client_ts,
                            "status": OfflineSyncEvent.STATUS_SYNCED,
                        },
                    )
                    if not event_created:
                        skipped.append(
                            {
                                "client_event_id": event_id,
                                "lesson_id": lesson_id,
                                "reason": "duplicate_event",
                                "status": "skipped",
                            }
                        )
                        continue

                prog, created = LessonProgress.objects.select_for_update().get_or_create(
                    student=user,
                    lesson=lesson,
                    defaults={
                        "completed": completed,
                        "completed_at": (client_ts or now) if completed else None,
                        "client_updated_at": client_ts or now,
                    },
                )
                if not created:
                    ref_ts = prog.client_updated_at or prog.completed_at
                    if client_ts and ref_ts and client_ts < ref_ts:
                        if event_id:
                            OfflineSyncEvent.objects.filter(
                                user=user, client_event_id=event_id
                            ).update(status=OfflineSyncEvent.STATUS_SKIPPED)
                        skipped.append(
                            {
                                "client_event_id": event_id,
                                "lesson_id": lesson_id,
                                "reason": "stale_event",
                                "status": "skipped",
                            }
                        )
                        continue
                    prog.completed = completed
                    prog.completed_at = (client_ts or now) if completed else None
                    prog.client_updated_at = client_ts or now
                    prog.save(
                        update_fields=[
                            "completed",
                            "completed_at",
                            "client_updated_at",
                            "last_viewed",
                        ]
                    )

                synced.append(
                    {
                        "client_event_id": event_id,
                        "lesson_id": lesson_id,
                        "completed": prog.completed,
                        "status": "synced",
                    }
                )
        except IntegrityError:
            skipped.append(
                {
                    "client_event_id": event_id,
                    "lesson_id": lesson_id,
                    "reason": "duplicate_event",
                    "status": "skipped",
                }
            )
        except Exception:
            failed.append(
                {
                    "client_event_id": event_id,
                    "lesson_id": lesson_id,
                    "reason": "server_error",
                    "status": "failed",
                }
            )

    return {
        "synced": synced,
        "skipped": skipped,
        "failed": failed,
        "batch_limit": MAX_SYNC_BATCH_SIZE,
        "remaining_in_request": max(0, len(items) - MAX_SYNC_BATCH_SIZE),
    }
