from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .atlas import model_keys
from .curriculum import ANATOMY, PROGRAMMES
from .models import Course, Lesson, Simulation


class KeralaMapTests(TestCase):
    def test_coverage(self):
        self.assertContains(self.client.get(reverse("library")), reverse("kerala_map"))
        landing = self.client.get(reverse("kerala_map"))
        self.assertContains(landing, "<details", count=10)
        self.assertEqual(sum(u.hours for u in ANATOMY), 60)
        self.assertEqual(len(PROGRAMMES["nursing"].stages), 8)
        for unit in ANATOMY:
            for key in unit.models:
                self.assertIn(key, model_keys())
                self.assertContains(landing, f"?model={key}")
        for slug, programme in PROGRAMMES.items():
            for idx, stage in enumerate(programme.stages, 1):
                with self.subTest(slug=slug, idx=idx):
                    res = self.client.get(reverse("kerala_stage", args=[slug, idx]))
                    self.assertContains(res, stage.title)
                    self.assertContains(res, programme.source)
                    self.assertTrue(
                        set(stage.topics + stage.simulations) <= model_keys()
                    )

    def test_invalid_stage(self):
        for args in [("nursing", 0), ("nursing", 9), ("other", 1)]:
            self.assertEqual(
                self.client.get(reverse("kerala_stage", args=args)).status_code, 404
            )

    def test_study_matches_respect_membership_and_publication(self):
        user = get_user_model()
        faculty = user.objects.create_user("teacher")
        student = user.objects.create_user("learner")
        course = Course.objects.create(
            title="Course", instructor=faculty, open_enrolment=True
        )
        Lesson.objects.create(
            course=course,
            published=True,
            public_sample=True,
            atlas_topic="heart",
            title="Public study",
        )
        Lesson.objects.create(
            course=course, published=True, atlas_topic="heart", title="Private study"
        )
        Lesson.objects.create(
            course=course, published=False, atlas_topic="heart", title="Draft study"
        )
        Lesson.objects.create(
            course=course, published=True, atlas_topic="eye", title="Unrelated study"
        )
        for archived in [False, True]:
            Simulation.objects.create(
                course=course,
                published=True,
                is_archived=archived,
                atlas_topic="lungs",
                title="Archived case" if archived else "Private case",
            )
        url = reverse("kerala_stage", args=["nursing", 3])
        for mode in ["guest", "unenrolled", "enrolled"]:
            if mode == "unenrolled":
                self.client.force_login(student)
            if mode == "enrolled":
                course.students.add(student)
            res = self.client.get(url)
            self.assertContains(res, "Public study")
            for title in ["Private case", "Private study"]:
                self.assertContains(res, title, count=int(mode == "enrolled"))
            for title in ["Draft study", "Archived case", "Unrelated study"]:
                self.assertNotContains(res, title)
        self.assertNotContains(
            self.client.get(reverse("kerala_stage", args=["mlt", 3])), "Private study"
        )
