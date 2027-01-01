"""Tests for MBBS-024 optional UserProfile curriculum edition/phase preferences."""

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import (
    Attempt,
    Course,
    CurriculumEdition,
    Lesson,
    ProfessionalPhase,
    Programme,
    UserProfile,
)
from .roles import ensure_profile, is_faculty_user


class UserProfileCurriculumPreferenceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.student = users.create_user("stu-m24", email="stu24@example.org")
        cls.other_student = users.create_user("other-m24", email="other24@example.org")
        cls.instructor = users.create_user("inst-m24", is_staff=True)
        cls.private_course = Course.objects.create(
            title="Restricted MBBS Course", instructor=cls.instructor
        )
        cls.private_lesson = Lesson.objects.create(
            course=cls.private_course, title="Restricted Lesson", body="Body", published=True
        )
        cls.attempt = Attempt.objects.create(
            student=cls.student, lesson=cls.private_lesson, score=1, answers=[]
        )

    def _make_editions(self):
        prog = Programme.objects.create(slug="mbbs", name="MBBS", short_name="MBBS")
        ed1 = CurriculumEdition.objects.create(
            programme=prog, slug="cbme-2018", title="CBME 2018", year=2018, issuing_body="MCI"
        )
        ed2 = CurriculumEdition.objects.create(
            programme=prog, slug="kuhs-mbbs-2023", title="KUHS 2023", year=2023, issuing_body="KUHS"
        )
        p1 = ProfessionalPhase.objects.create(edition=ed1, slug="p1", name="Phase I", ordinal=1)
        p2 = ProfessionalPhase.objects.create(edition=ed2, slug="p1", name="Year 1", ordinal=1)
        return ed1, ed2, p1, p2

    def test_empty_curriculum_state_and_existing_account_compatibility(self):
        # No CurriculumEdition rows exist yet.
        self.assertEqual(CurriculumEdition.objects.count(), 0)
        self.client.force_login(self.student)
        page = self.client.get(reverse("account_profile"))
        self.assertEqual(page.status_code, 200)
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student 24",
                "email": "stu24@example.org",
                "study_period": "nursing-2021-p01",
            },
        )
        self.assertEqual(resp.status_code, 302)
        profile = UserProfile.objects.get(user=self.student)
        self.assertEqual(profile.study_period, "nursing-2021-p01")
        self.assertIsNone(profile.curriculum_edition)
        self.assertIsNone(profile.current_phase)

    def test_optional_preferences_and_no_privilege_or_enrolment_side_effects(self):
        ed1, ed2, p1, p2 = self._make_editions()
        self.client.force_login(self.student)
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student 24",
                "email": "stu24@example.org",
                "study_period": "mbbs-2023-p01",
                "curriculum_edition": ed1.pk,
                "current_phase": p1.pk,
            },
        )
        self.assertEqual(resp.status_code, 302)
        profile = UserProfile.objects.get(user=self.student)
        self.assertEqual(profile.study_period, "mbbs-2023-p01")
        self.assertEqual(profile.curriculum_edition_id, ed1.pk)
        self.assertEqual(profile.current_phase_id, p1.pk)

        # No automatic enrolment, faculty access, or course access granted!
        self.assertEqual(self.student.courses.count(), 0)
        self.assertFalse(is_faculty_user(self.student))
        self.assertEqual(
            self.client.get(reverse("lesson", args=[self.private_lesson.pk])).status_code, 404
        )
        self.assertTrue(Attempt.objects.filter(pk=self.attempt.pk).exists())

        # Changing preferences preserves study_period and attempt history.
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student 24",
                "email": "stu24@example.org",
                "curriculum_edition": ed2.pk,
                "current_phase": p2.pk,
            },
        )
        self.assertEqual(resp.status_code, 302)
        profile.refresh_from_db()
        self.assertEqual(profile.study_period, "mbbs-2023-p01")
        self.assertEqual(profile.curriculum_edition_id, ed2.pk)
        self.assertEqual(profile.current_phase_id, p2.pk)
        self.assertTrue(Attempt.objects.filter(pk=self.attempt.pk).exists())

        # Partial POST changing only edition while persisted phase belongs to ed2 -> rejected cleanly (HTTP 200 form error, no 500).
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student 24",
                "email": "stu24@example.org",
                "curriculum_edition": ed1.pk,
            },
        )
        self.assertEqual(resp.status_code, 200)
        profile.refresh_from_db()
        self.assertEqual(profile.curriculum_edition_id, ed2.pk)
        self.assertEqual(profile.current_phase_id, p2.pk)

        # Mismatched edition/phase in full POST -> rejected cleanly (HTTP 200).
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student 24",
                "email": "stu24@example.org",
                "curriculum_edition": ed1.pk,
                "current_phase": p2.pk,
            },
        )
        self.assertEqual(resp.status_code, 200)
        # Phase without edition -> rejected cleanly (HTTP 200).
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student 24",
                "email": "stu24@example.org",
                "curriculum_edition": "",
                "current_phase": p1.pk,
            },
        )
        self.assertEqual(resp.status_code, 200)

    def test_partial_model_update_and_cross_user_isolation(self):
        ed1, ed2, p1, p2 = self._make_editions()
        profile = ensure_profile(self.student)
        profile.curriculum_edition = ed1
        profile.current_phase = p1
        profile.save()

        # Mutate both in memory, save only edition -> rejected.
        profile.curriculum_edition = ed2
        profile.current_phase = p2
        with self.assertRaises(ValidationError) as ctx:
            profile.save(update_fields=["curriculum_edition"])
        self.assertIn("current_phase", ctx.exception.message_dict)
        with self.assertRaises(ValidationError):
            profile.save(update_fields=["curriculum_edition_id"])
        with self.assertRaises(ValidationError):
            profile.save(update_fields=["current_phase"])
        with self.assertRaises(ValidationError):
            profile.save(update_fields=["current_phase_id"])

        # Saving unrelated field succeeds.
        profile.institution = "Test College"
        profile.save(update_fields=["institution"])
        profile.refresh_from_db()
        self.assertEqual(profile.curriculum_edition_id, ed1.pk)
        self.assertEqual(profile.current_phase_id, p1.pk)
        self.assertEqual(profile.institution, "Test College")

        # Clearing edition while phase is set -> rejected.
        profile.curriculum_edition = None
        with self.assertRaises(ValidationError):
            profile.save(update_fields=["curriculum_edition"])

        # Phase reparenting blocked while profile references it.
        p1.edition = ed2
        with self.assertRaises(ValidationError):
            p1.save(update_fields=["edition"])

        # Other user's profile is completely unaffected and profile view edits only request.user.
        self.client.force_login(self.other_student)
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Other User",
                "email": "other24@example.org",
                "user": self.student.pk,
                "curriculum_edition": ed2.pk,
                "current_phase": p2.pk,
            },
        )
        self.assertEqual(resp.status_code, 302)
        profile.refresh_from_db()
        self.assertEqual(profile.curriculum_edition_id, ed1.pk)
        other_profile = UserProfile.objects.get(user=self.other_student)
        self.assertEqual(other_profile.curriculum_edition_id, ed2.pk)
