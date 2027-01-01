"""MBBS-003 server-side offline regression tests complementing tests/offline.test.mjs."""

import json
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Course, Lesson, LessonProgress, OfflineSyncEvent, Question


class OfflineRegressionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.student_a = users.create_user("off-stu-a")
        cls.student_b = users.create_user("off-stu-b")
        cls.owner = users.create_user("off-owner", is_staff=True)
        cls.course = Course.objects.create(title="Offline Course", instructor=cls.owner)
        cls.course.students.add(cls.student_a)
        cls.lesson = Lesson.objects.create(
            course=cls.course, title="Offline Lesson", body="Body", published=True
        )
        cls.quiz_lesson = Lesson.objects.create(
            course=cls.course, title="Quiz Lesson", body="Body", published=True
        )
        Question.objects.create(
            lesson=cls.quiz_lesson,
            objective="Obj",
            prompt="Prompt?",
            option_a="A",
            option_b="B",
            option_c="C",
            correct="A",
            explanation="Exp",
        )

    def test_service_worker_excludes_private_prefixes(self):
        resp = self.client.get(reverse("service_worker"))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Service-Worker-Allowed"], "/")
        self.assertEqual(resp["Cache-Control"], "no-cache")
        body = resp.content.decode("utf-8")
        for prefix in ("/dashboard/", "/results/", "/reports/", "/account/", "/admin/", "/api/"):
            self.assertIn(prefix, body)
        self.assertIn("CLEAR_PRIVATE_CACHE", body)
        self.assertIn("medved-offline-lessons-v2:", body)

    def test_unauthenticated_returns_json_401(self):
        resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps({"items": [{"client_event_id": "e1", "lesson_id": self.lesson.pk}]}),
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 401)
        self.assertEqual(resp.json()["code"], "auth_required")

    def test_cross_account_isolation_batch_cap_dedup_stale_and_quiz_gate(self):
        # Student B (not enrolled) cannot sync Student A's lesson.
        self.client.force_login(self.student_b)
        resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {"items": [{"client_event_id": "b1", "lesson_id": self.lesson.pk, "completed": True}]}
            ),
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["skipped"][0]["reason"], "not_enrolled")
        self.assertFalse(LessonProgress.objects.filter(student=self.student_b).exists())

        # Student A: 55-item batch caps at 50 and reports remaining_in_request=5.
        self.client.force_login(self.student_a)
        items = [
            {"client_event_id": f"cap-{i}", "lesson_id": self.lesson.pk, "completed": True}
            for i in range(55)
        ]
        resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps({"items": items}),
            content_type="application/json",
        )
        data = resp.json()
        self.assertEqual(data["batch_limit"], 50)
        self.assertEqual(data["remaining_in_request"], 5)
        self.assertEqual(len(data["synced"]) + len(data["skipped"]), 50)

        # Duplicate event ID skipped cleanly.
        resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {"items": [{"client_event_id": "cap-0", "lesson_id": self.lesson.pk, "completed": True}]}
            ),
            content_type="application/json",
        )
        self.assertEqual(resp.json()["skipped"][0]["reason"], "duplicate_event")

        # Stale timestamp skipped cleanly.
        older = (timezone.now() - timedelta(days=2)).isoformat()
        resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "client_event_id": "stale-1",
                            "lesson_id": self.lesson.pk,
                            "completed": False,
                            "client_timestamp": older,
                        }
                    ]
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(resp.json()["skipped"][0]["reason"], "stale_event")
        self.assertTrue(LessonProgress.objects.get(student=self.student_a, lesson=self.lesson).completed)

        # Quiz lesson cannot be marked completed offline without an Attempt.
        resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "client_event_id": "quiz-1",
                            "lesson_id": self.quiz_lesson.pk,
                            "completed": True,
                        }
                    ]
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(resp.json()["skipped"][0]["reason"], "quiz_required")
        self.assertTrue(OfflineSyncEvent.objects.filter(user=self.student_a, client_event_id="quiz-1").exists())
