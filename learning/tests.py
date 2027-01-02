from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Attempt, Course, Lesson


class LearningTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo")
        cls.student = get_user_model().objects.create_user("student")
        cls.other = get_user_model().objects.create_user("other")
        cls.teacher = get_user_model().objects.create_user("teacher", is_staff=True)
        cls.teacher.groups.add(Group.objects.get(name="Faculty"))
        cls.lesson = Lesson.objects.get()
        cls.course = cls.lesson.course
        cls.course.instructor = cls.teacher
        cls.course.save()
        cls.course.students.add(cls.student)
        cls.quiz = reverse("quiz", args=[cls.lesson.pk])
        cls.answers = {str(q.pk): q.correct for q in cls.lesson.questions.all()}

    def test_public_preview_does_not_store_scores(self):
        self.assertContains(self.client.get(reverse("library")), "Anatomical planes")
        for user in [None, self.other]:
            if user:
                self.client.force_login(user)
            response = self.client.post(self.quiz, self.answers)
            self.assertContains(response, "3 of 3 correct")
        self.assertFalse(Attempt.objects.exists())

    def test_private_and_draft_lessons(self):
        self.lesson.public_sample = False
        self.lesson.save()
        path = reverse("lesson", args=[self.lesson.pk])
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(path).status_code, 404)
        self.assertEqual(self.client.post(self.quiz, self.answers).status_code, 404)
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(path).status_code, 200)
        self.lesson.published = False
        self.lesson.save()
        self.assertEqual(self.client.get(path).status_code, 404)
        self.assertEqual(self.client.post(self.quiz, self.answers).status_code, 404)
        self.assertNotContains(self.client.get("/courses/"), self.lesson.title)

    def test_incomplete_and_forged_submissions(self):
        self.client.force_login(self.student)
        for data in [{}, dict.fromkeys(self.answers, "Z")]:
            response = self.client.post(self.quiz, data)
            self.assertTrue(response.context["form"].errors)
        self.assertFalse(Attempt.objects.exists())

    def test_results_are_private_and_stay_consistent_after_edits(self):
        self.client.force_login(self.student)
        response = self.client.post(self.quiz, self.answers)
        self.assertEqual(response.status_code, 302)
        self.lesson.questions.update(prompt="An updated question")
        self.assertNotContains(self.client.get(response.url), "An updated question")
        self.assertContains(self.client.get("/courses/"), "3/3")
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(response.url).status_code, 404)

    def test_first_attempt_report_is_instructor_only(self):
        self.client.force_login(self.student)
        self.client.post(self.quiz, dict.fromkeys(self.answers, "A"))
        self.client.post(self.quiz, self.answers)
        report = reverse("report", args=[self.lesson.pk])
        self.assertEqual(self.client.get(report).status_code, 404)
        self.client.force_login(self.teacher)
        response = self.client.get(report)
        self.assertEqual(response.context["count"], 1)
        self.assertEqual(len(response.context["missed"]), 2)
        self.assertContains(response, "1/3")
        self.assertContains(response, "3/3")

    def test_faculty_edit_scope(self):
        other_course = Course.objects.create(
            title="Other course", instructor=self.other
        )
        private = Lesson.objects.create(course=other_course, title="Private material")
        self.client.force_login(self.teacher)
        page = self.client.get("/admin/learning/lesson/")
        self.assertContains(page, self.lesson.title)
        self.assertNotContains(page, private.title)
        add_page = self.client.get("/admin/learning/lesson/add/")
        self.assertContains(add_page, self.course.title)
        self.assertNotContains(add_page, other_course.title)
        self.assertNotContains(add_page, 'name="public_sample"')
        self.assertEqual(self.client.get("/admin/learning/course/").status_code, 403)
        self.assertEqual(
            self.client.get(f"/admin/learning/lesson/{private.pk}/change/").status_code,
            302,
        )
