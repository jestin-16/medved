from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Attempt, Course, FacultyApplication, Lesson, Question

User = get_user_model()


class DashboardWorkflowTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.pw = "Medved-dash-9921"
        cls.admin = User.objects.create_superuser(
            "chief_admin", "chief@medved.local", cls.pw
        )
        cls.student2 = User.objects.create_user(
            "student_two", "s2@medved.local", cls.pw
        )
        cls.other_faculty = User.objects.create_user(
            "other_prof", "op@medved.local", cls.pw, is_staff=True
        )
        # Ensure other_prof is approved faculty via Faculty group
        from .roles import ensure_faculty_group

        cls.other_faculty.groups.add(ensure_faculty_group())
        cls.other_course = Course.objects.create(
            title="Other Faculty Course", instructor=cls.other_faculty
        )

    def test_full_end_to_end_faculty_student_admin_isolation(self):
        # 1. Register an instructor via faculty signup
        resp = self.client.post(
            reverse("signup_faculty"),
            {
                "full_name": "Dr Meera Iyer",
                "username": "meera_iyer",
                "email": "meera@medved.local",
                "institution": "National Medical College",
                "department": "Anatomy",
                "password1": self.pw,
                "password2": self.pw,
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("student_dashboard"))
        instructor = User.objects.get(username="meera_iyer")
        app = FacultyApplication.objects.get(applicant=instructor)

        # 2. Admin approves instructor and assigns a private course
        self.client.force_login(self.admin)
        admin_page = self.client.get(reverse("admin_dashboard"))
        self.assertContains(admin_page, "meera_iyer")
        self.assertContains(admin_page, "National Medical College")

        self.client.post(
            reverse("admin_application_decide", args=[app.pk]),
            {"decision": "approve", "decision_note": "Verified faculty ID"},
        )
        self.client.post(
            reverse("admin_course_create"),
            {
                "title": "Thoracic Anatomy",
                "instructor": instructor.pk,
                "open_enrolment": "",
            },
        )
        course = Course.objects.get(title="Thoracic Anatomy")
        self.assertFalse(course.open_enrolment)

        # 3. Instructor creates and publishes a lesson with linked 3D model and quiz
        self.client.force_login(instructor)
        fac_dash = self.client.get(reverse("faculty_dashboard"))
        self.assertContains(fac_dash, "Thoracic Anatomy")
        self.assertNotContains(fac_dash, "Other Faculty Course")

        self.client.post(
            reverse("faculty_course_lesson_create", args=[course.pk]),
            {
                "course": course.pk,
                "title": "Cardiac chambers",
                "atlas_topic": "heart",
                "body": "Explore the four chambers of the heart.",
                "source_url": "",
                "published": "on",
                "public_sample": "on",  # forged field must stay False
            },
        )
        lesson = Lesson.objects.get(course=course, title="Cardiac chambers")
        self.assertFalse(lesson.public_sample)

        self.client.post(
            reverse("faculty_lesson_questions", args=[lesson.pk]),
            {
                "objective": "Identify systemic pump",
                "prompt": "Which chamber pumps into the aorta?",
                "option_a": "Left ventricle",
                "option_b": "Right atrium",
                "option_c": "Right ventricle",
                "correct": "A",
                "explanation": "The left ventricle ejects blood into the aorta.",
            },
        )
        self.client.post(
            reverse("faculty_lesson_questions", args=[lesson.pk]),
            {
                "objective": "Trace venous return",
                "prompt": "Which chamber receives the venae cavae?",
                "option_a": "Left atrium",
                "option_b": "Right atrium",
                "option_c": "Left ventricle",
                "correct": "B",
                "explanation": "Systemic veins drain into the right atrium.",
            },
        )
        q1, q2 = list(lesson.questions.order_by("pk"))

        # 4. Register Student 1; private course cannot be self-enrolled; admin adds to roster
        self.client.post(reverse("logout"))
        self.client.post(
            reverse("signup_student"),
            {
                "full_name": "Rohan Das",
                "username": "rohan_das",
                "email": "rohan@medved.local",
                "password1": self.pw,
                "password2": self.pw,
            },
        )
        student1 = User.objects.get(username="rohan_das")
        self.assertEqual(
            self.client.post(reverse("enrol", args=[course.pk])).status_code, 404
        )

        self.client.force_login(self.admin)
        self.client.post(
            reverse("admin_course_roster", args=[course.pk]),
            {"action": "add", "username": student1.username},
        )

        # 5. Student 1 bookmarks heart, views lesson, takes quiz twice (miss 1st, pass 2nd)
        self.client.force_login(student1)
        self.client.post(reverse("bookmark"), {"key": "heart", "save": "1"})
        dash_before = self.client.get(reverse("student_dashboard"))
        self.assertContains(dash_before, "Cardiac chambers")
        self.assertContains(dash_before, "0 of 1 lesson (0%)")
        self.assertContains(dash_before, "Heart")

        self.client.get(reverse("lesson", args=[lesson.pk]))
        # Attempt 1: miss q1, pass q2 -> 1/2
        self.client.post(
            reverse("quiz", args=[lesson.pk]),
            {str(q1.pk): "B", str(q2.pk): "B"},
        )
        # Attempt 2: pass both -> 2/2
        self.client.post(
            reverse("quiz", args=[lesson.pk]),
            {str(q1.pk): "A", str(q2.pk): "B"},
        )

        dash_after = self.client.get(reverse("student_dashboard"))
        self.assertContains(dash_after, "1 of 1 lesson (100%)")
        self.assertContains(dash_after, "1/2")
        self.assertContains(dash_after, "2/2")

        # 6. Instructor edits question prompt; snapshot on Student 1 results stays unchanged
        self.client.force_login(instructor)
        self.client.post(
            reverse("faculty_question_edit", args=[q1.pk]),
            {
                "objective": "Identify systemic pump",
                "prompt": "Edited prompt text",
                "option_a": "Left ventricle",
                "option_b": "Right atrium",
                "option_c": "Right ventricle",
                "correct": "A",
                "explanation": "Updated explanation.",
            },
        )
        report_resp = self.client.get(reverse("report", args=[lesson.pk]))
        self.assertEqual(report_resp.status_code, 200)
        self.assertContains(report_resp, "Identify systemic pump")
        self.assertContains(report_resp, "First attempt")
        self.assertContains(report_resp, "Retake #2")
        self.assertContains(report_resp, "rohan_das")

        # Verify Student 1's saved result retains original prompt
        self.client.force_login(student1)
        attempt1 = Attempt.objects.filter(student=student1).order_by("pk").first()
        res_resp = self.client.get(reverse("result", args=[attempt1.pk]))
        self.assertContains(res_resp, "Which chamber pumps into the aorta?")
        self.assertNotContains(res_resp, "Edited prompt text")

        # 7. Student 2 and unrelated Instructor 2 must NOT see Student 1's records or Instructor 1's course/report
        self.client.force_login(self.student2)
        s2_dash = self.client.get(reverse("student_dashboard"))
        self.assertNotContains(s2_dash, "Thoracic Anatomy")
        self.assertNotContains(s2_dash, "rohan_das")
        self.assertEqual(
            self.client.get(reverse("result", args=[attempt1.pk])).status_code, 404
        )

        self.client.force_login(self.other_faculty)
        f2_dash = self.client.get(reverse("faculty_dashboard"))
        self.assertNotContains(f2_dash, "Thoracic Anatomy")
        self.assertNotContains(f2_dash, "rohan_das")
        self.assertEqual(
            self.client.get(reverse("report", args=[lesson.pk])).status_code, 404
        )
        self.assertEqual(
            self.client.get(
                reverse("faculty_lesson_edit", args=[lesson.pk])
            ).status_code,
            404,
        )
        self.assertEqual(
            self.client.get(
                reverse("faculty_lesson_questions", args=[lesson.pk])
            ).status_code,
            404,
        )

    def test_empty_course_and_last_admin_lockout_protection(self):
        # Empty course without lessons works gracefully on student dashboard
        empty_course = Course.objects.create(
            title="Empty Anatomy Seminar", instructor=self.other_faculty
        )
        empty_course.students.add(self.student2)
        self.client.force_login(self.student2)
        resp = self.client.get(reverse("student_dashboard"))
        self.assertContains(resp, "Empty Anatomy Seminar")
        self.assertContains(resp, "0 published lessons")

        # Last active administrator cannot be deactivated or demoted
        self.client.force_login(self.admin)
        self.client.post(
            reverse("admin_user_update", args=[self.admin.pk]),
            {"action": "toggle_active"},
        )
        self.admin.refresh_from_db()
        self.assertTrue(self.admin.is_active)

        self.client.post(
            reverse("admin_user_update", args=[self.admin.pk]),
            {"action": "toggle_admin"},
        )
        self.admin.refresh_from_db()
        self.assertTrue(self.admin.is_superuser)

        # Direct admin ModelAdmin guard also blocks deactivating last superuser
        with self.assertRaises(ValidationError):
            self.admin.is_active = False
            from .admin import MedvedUserAdmin
            from django.contrib.admin.sites import AdminSite

            ma = MedvedUserAdmin(User, AdminSite())
            ma.save_model(None, self.admin, None, change=True)
