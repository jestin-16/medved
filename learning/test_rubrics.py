from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Attempt, Course, Lesson, LessonProgress, Rubric, RubricSubmission
from .roles import ensure_faculty_group, user_can_access_next


class RubricTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.faculty = users.create_user("author", is_staff=True)
        cls.other = users.create_user("other", is_staff=True)
        ensure_faculty_group().user_set.add(cls.faculty, cls.other)
        cls.student = users.create_user("learner")
        cls.peer = users.create_user("peer")
        cls.course = Course.objects.create(title="Practice", instructor=cls.faculty)
        cls.course.students.add(cls.student, cls.peer)
        cls.lesson = Lesson.objects.create(
            course=cls.course,
            title="Exercise",
            body="Instructions",
            published=True,
            public_sample=True,
        )
        cls.edit = reverse("faculty_lesson_rubric", args=[cls.lesson.pk])
        cls.write = reverse("lesson_rubric", args=[cls.lesson.pk])
        cls.view = reverse("lesson", args=[cls.lesson.pk])
        cls.assignment = dict(
            kind="prescription",
            prompt="Audit this fictional case.",
            criteria="Reasoning\nClarity",
            version=0,
        )

    def publish(self):
        self.client.force_login(self.faculty)
        self.assertContains(self.client.get(self.edit), "Create an assignment")
        self.assertRedirects(self.client.post(self.edit, self.assignment), self.edit)
        return self.lesson.rubrics.get(active=True)

    def submit(self):
        version = self.publish()
        self.client.force_login(self.student)
        self.assertContains(self.client.get(self.view), self.write)
        self.assertContains(self.client.get(self.write), "Reasoning")
        self.assertRedirects(
            self.client.post(
                self.write,
                dict(version=version.pk, response="Private response", marks=[4, 4]),
            ),
            self.write,
        )
        return RubricSubmission.objects.get()

    def review_url(self, submission):
        return reverse("faculty_lesson_review", args=[self.lesson.pk, submission.pk])

    def test_manual_review_is_final_and_not_a_quiz(self):
        submission = self.submit()
        self.assertIsNone(submission.reviewer)
        self.assertEqual(submission.marks, [])
        self.assertContains(self.client.get(self.write), "Awaiting faculty review")
        self.client.post(
            self.write, dict(version=submission.rubric_id, response="Replacement")
        )
        self.client.force_login(self.faculty)
        url = self.review_url(submission)
        self.assertContains(self.client.get(self.edit), url)
        self.assertContains(self.client.get(url), "Private response")
        a, b = submission.rubric.criteria.all()
        marks = {
            f"mark_{a.pk}": 0,
            f"mark_{b.pk}": 4,
            "feedback": "Consider the details.",
        }
        for bad in [-1, 5, 1.2, ""]:
            self.client.post(url, {**marks, f"mark_{a.pk}": bad})
        self.client.post(url, {**marks, "feedback": "  "})
        submission.refresh_from_db()
        self.assertIsNone(submission.reviewed_at)
        self.assertRedirects(self.client.post(url, marks), url)
        self.client.post(url, {**marks, "feedback": "Changed"})
        submission.refresh_from_db()
        self.assertEqual(submission.feedback, marks["feedback"])
        self.assertEqual(submission.reviewer, self.faculty)
        self.assertEqual(
            submission.marks,
            [
                {"criterion": "Reasoning", "points": 0},
                {"criterion": "Clarity", "points": 4},
            ],
        )
        self.client.force_login(self.student)
        page = self.client.get(self.write)
        self.assertContains(page, "Consider the details.")
        self.assertIn("no-store", page["Cache-Control"])
        self.assertFalse(Attempt.objects.exists())
        self.assertFalse(LessonProgress.objects.filter(completed=True).exists())

    def test_student_isolation_and_enrolment(self):
        submission = self.submit()
        url = self.review_url(submission)
        for path in [url, self.edit]:
            self.assertEqual(self.client.get(path).status_code, 404)
            self.assertEqual(self.client.post(path, {}).status_code, 404)
        self.client.force_login(self.peer)
        self.assertNotContains(self.client.get(self.write), "Private response")
        self.assertEqual(self.client.get(url).status_code, 404)
        self.course.students.remove(self.student)
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(self.write).status_code, 404)
        self.assertNotContains(self.client.get(self.view), self.write)
        self.client.logout()
        self.assertEqual(self.client.get(self.write).status_code, 302)
        self.assertNotContains(self.client.get(self.view), self.write)

    def test_faculty_boundaries(self):
        submission = self.submit()
        self.client.force_login(self.other)
        for path in [self.edit, self.review_url(submission)]:
            self.assertFalse(user_can_access_next(self.other, path))
            self.assertEqual(self.client.get(path).status_code, 404)
            self.assertEqual(self.client.post(path, self.assignment).status_code, 404)
        self.faculty.groups.clear()
        self.client.force_login(self.faculty)
        self.assertEqual(self.client.get(self.edit).status_code, 404)
        self.assertEqual(self.client.get(self.review_url(submission)).status_code, 404)

    def test_no_self_review_after_reassignment(self):
        submission = self.submit()
        self.student.is_staff = True
        self.student.save()
        self.student.groups.add(ensure_faculty_group())
        self.course.instructor = self.student
        self.course.save()
        self.assertEqual(self.client.get(self.review_url(submission)).status_code, 404)
        self.assertEqual(self.client.get(self.write).status_code, 404)
        with self.assertRaises(IntegrityError), transaction.atomic():
            RubricSubmission.objects.update(
                reviewer=self.student,
                reviewed_at=timezone.now(),
                marks=[1, 2],
                feedback="Own",
            )

    def test_stale_draft_and_criteria_history(self):
        submission = self.submit()
        self.client.force_login(self.faculty)
        self.client.post(
            self.edit,
            {
                **self.assignment,
                "kind": "reflection",
                "version": submission.rubric_id,
                "criteria": "New standard",
                "prompt": "Revised exercise",
            },
        )
        self.client.post(self.edit, self.assignment)
        self.assertEqual(Rubric.objects.count(), 2)
        review = self.client.get(self.review_url(submission))
        self.assertContains(review, "Reasoning")
        self.assertNotContains(review, "New standard")
        self.client.force_login(self.peer)
        self.client.post(
            self.write, dict(version=submission.rubric_id, response="Too late")
        )
        self.assertEqual(RubricSubmission.objects.count(), 1)
        self.assertContains(self.client.get(self.write), "Revised exercise")
        self.lesson.published = False
        self.lesson.save()
        self.assertEqual(self.client.get(self.write).status_code, 404)

    def test_invalid_criteria_and_closed_assignments(self):
        self.client.force_login(self.faculty)
        for invalid in [
            "",
            "Clarity\nclarity",
            "x" * 201,
            "\n".join(map(str, range(11))),
        ]:
            self.client.post(self.edit, {**self.assignment, "criteria": invalid})
        self.assertFalse(Rubric.objects.exists())
        submission = self.submit()
        self.client.force_login(self.faculty)
        self.client.post(self.edit, dict(version=submission.rubric_id, action="close"))
        self.assertFalse(Rubric.objects.filter(active=True).exists())
        self.client.force_login(self.student)
        self.assertContains(self.client.get(self.view), self.write)
        self.assertContains(self.client.get(self.write), "Private response")
        self.assertNotContains(
            self.client.get(reverse("lesson_offline_content", args=[self.lesson.pk])),
            "Private response",
        )
        self.client.force_login(self.peer)
        self.assertNotContains(self.client.get(self.view), self.write)
        self.client.post(
            self.write, dict(version=submission.rubric_id, response="Too late")
        )
        self.assertEqual(RubricSubmission.objects.count(), 1)
