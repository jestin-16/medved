from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core import mail
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Attempt, Course, FacultyApplication, Lesson, RoleAuditEntry
from .roles import (
    approve_faculty_application,
    decline_faculty_application,
    ensure_faculty_group,
    is_faculty_user,
    revoke_faculty_access,
)

User = get_user_model()


class AccountAndRoleTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo")
        cls.password = "Medved-test-pass-9182"
        cls.admin = User.objects.create_superuser(
            "admin_user", "admin@medved.local", cls.password
        )
        cls.student = User.objects.create_user(
            "student_one", "s1@medved.local", cls.password
        )
        cls.teacher = User.objects.create_user(
            "faculty_one", "f1@medved.local", cls.password, is_staff=True
        )
        cls.teacher.groups.add(Group.objects.get(name="Faculty"))
        cls.other_teacher = User.objects.create_user(
            "faculty_two", "f2@medved.local", cls.password, is_staff=True
        )
        cls.other_teacher.groups.add(Group.objects.get(name="Faculty"))

        cls.lesson = Lesson.objects.get(public_sample=True)
        cls.course = cls.lesson.course
        cls.course.instructor = cls.teacher
        cls.course.save()
        cls.course.students.add(cls.student)

    def test_faculty_group_exists_without_seed_demo(self):
        group = ensure_faculty_group()
        self.assertEqual(group.name, "Faculty")
        self.assertTrue(group.permissions.filter(codename="add_lesson").exists())

    def test_student_signup_ignores_forged_privilege_fields(self):
        self.client.post("/bookmarks/", {"key": "heart", "save": "1"})
        resp = self.client.post(
            reverse("signup_student"),
            {
                "full_name": "Priya Nair",
                "username": "priya_nair",
                "email": "priya@medved.local",
                "password1": self.password,
                "password2": self.password,
                "is_staff": "1",
                "is_superuser": "1",
                "groups": "Faculty",
                "status": "approved",
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("student_dashboard"))
        user = User.objects.get(username="priya_nair")
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertFalse(user.groups.exists())
        self.assertEqual(user.profile.full_name, "Priya Nair")
        self.assertEqual(user.bookmarks.get().key, "heart")

    def test_faculty_signup_pending_workflow_and_duplicate_guard(self):
        self.client.post("/bookmarks/", {"key": "skull", "save": "1"})
        resp = self.client.post(
            reverse("signup_faculty"),
            {
                "full_name": "Dr Arjun Rao",
                "username": "dr_rao",
                "email": "rao@medved.local",
                "institution": "City Medical College",
                "department": "Anatomy",
                "password1": self.password,
                "password2": self.password,
                "is_staff": "true",
                "is_superuser": "true",
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("student_dashboard"))
        applicant = User.objects.get(username="dr_rao")
        self.assertFalse(applicant.is_staff)
        self.assertFalse(applicant.is_superuser)
        self.assertFalse(is_faculty_user(applicant))
        self.assertEqual(applicant.bookmarks.get().key, "skull")
        app = FacultyApplication.objects.get(applicant=applicant)
        self.assertEqual(app.status, FacultyApplication.STATUS_PENDING)

        # Pending faculty cannot access faculty or admin dashboards
        self.assertEqual(self.client.get(reverse("faculty_dashboard")).status_code, 403)
        self.assertEqual(self.client.get(reverse("admin_dashboard")).status_code, 403)

        # Duplicate pending application is blocked
        self.client.post(
            reverse("faculty_apply"),
            {"institution": "Other", "department": "Physiology"},
        )
        self.assertEqual(
            FacultyApplication.objects.filter(
                applicant=applicant, status=FacultyApplication.STATUS_PENDING
            ).count(),
            1,
        )

    def test_approval_decline_and_revocation_preserve_history(self):
        applicant = User.objects.create_user(
            "pending_doc", "pdoc@medved.local", self.password
        )
        app = FacultyApplication.objects.create(
            applicant=applicant,
            institution="State Medical Institute",
            department="Anatomy",
        )
        self.assertTrue(approve_faculty_application(app, self.admin, "Verified ID"))
        # Repeat approval is safe/idempotent
        self.assertFalse(approve_faculty_application(app, self.admin, "Repeat"))
        applicant.refresh_from_db()
        self.assertTrue(is_faculty_user(applicant))

        # Assign a course and record student attempt
        course = Course.objects.create(title="Neuro", instructor=applicant)
        course.students.add(self.student)
        lesson = Lesson.objects.create(
            course=course, title="Cranial nerves", body="Notes", published=True
        )
        Attempt.objects.create(
            student=self.student,
            lesson=lesson,
            score=1,
            answers=[{"objective": "CN I", "passed": True}],
        )

        # Approved faculty can open report
        self.client.force_login(applicant)
        self.assertEqual(
            self.client.get(reverse("report", args=[lesson.pk])).status_code, 200
        )

        # Revoke faculty access
        ok, _ = revoke_faculty_access(applicant, self.admin, "Semester ended")
        self.assertTrue(ok)
        applicant.refresh_from_db()
        self.assertFalse(is_faculty_user(applicant))
        self.assertFalse(applicant.is_staff)

        # Revoked teacher immediately loses teaching and report access, while student history stays intact
        self.assertEqual(self.client.get(reverse("faculty_dashboard")).status_code, 403)
        self.assertEqual(
            self.client.get(reverse("report", args=[lesson.pk])).status_code, 404
        )
        self.assertEqual(Attempt.objects.filter(lesson=lesson).count(), 1)
        self.assertTrue(
            RoleAuditEntry.objects.filter(target=applicant, action="revoked").exists()
        )

        # Declined applicant can apply again later
        other = User.objects.create_user("declined_doc", "ddoc@medved.local", self.password)
        app2 = FacultyApplication.objects.create(
            applicant=other, institution="Inst", department="Dept"
        )
        self.assertTrue(decline_faculty_application(app2, self.admin, "Missing dept"))
        other.refresh_from_db()
        self.assertFalse(is_faculty_user(other))
        self.client.force_login(other)
        self.client.post(
            reverse("faculty_apply"),
            {"institution": "Inst", "department": "Anatomy"},
        )
        self.assertEqual(
            other.faculty_applications.filter(
                status=FacultyApplication.STATUS_PENDING
            ).count(),
            1,
        )

    def test_login_next_validation_and_role_routing(self):
        # Unsafe external redirect blocked
        resp = self.client.post(
            reverse("login"),
            {
                "username": self.student.username,
                "password": self.password,
                "next": "https://evil.example/steal",
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("student_dashboard"))

        # Protocol-relative redirect blocked
        self.client.post(reverse("logout"))
        resp = self.client.post(
            reverse("login"),
            {
                "username": self.student.username,
                "password": self.password,
                "next": "//evil.example",
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("student_dashboard"))

        # Unauthorized next URL (student -> admin/faculty dashboard) falls back to role dashboard
        self.client.post(reverse("logout"))
        resp = self.client.post(
            reverse("login"),
            {
                "username": self.student.username,
                "password": self.password,
                "next": reverse("admin_dashboard"),
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("student_dashboard"))

        # Other instructor -> another course's report falls back to dashboard
        self.client.post(reverse("logout"))
        resp = self.client.post(
            reverse("login"),
            {
                "username": self.other_teacher.username,
                "password": self.password,
                "next": reverse("report", args=[self.lesson.pk]),
            },
            follow=True,
        )
        self.assertRedirects(resp, reverse("faculty_dashboard"))

        # Permitted local next URL works
        self.client.post(reverse("logout"))
        resp = self.client.post(
            reverse("login"),
            {
                "username": self.student.username,
                "password": self.password,
                "next": "/library/",
            },
        )
        self.assertRedirects(resp, "/library/")

        # Admin routes to admin dashboard
        self.client.post(reverse("logout"))
        resp = self.client.post(
            reverse("login"),
            {"username": self.admin.username, "password": self.password},
            follow=True,
        )
        self.assertRedirects(resp, reverse("admin_dashboard"))

    def test_profile_password_change_and_reset_flow(self):
        self.client.force_login(self.student)
        resp = self.client.post(
            reverse("account_profile"),
            {
                "full_name": "Student Updated",
                "email": "student1_new@medved.local",
                "institution": "Med School",
                "department": "Nursing",
            },
        )
        self.assertRedirects(resp, reverse("account_profile"))
        self.student.refresh_from_db()
        self.assertEqual(self.student.email, "student1_new@medved.local")
        self.assertEqual(self.student.profile.full_name, "Student Updated")

        new_pass = "New-Medved-pass-5541"
        resp = self.client.post(
            reverse("password_change"),
            {
                "old_password": self.password,
                "new_password1": new_pass,
                "new_password2": new_pass,
            },
        )
        self.assertRedirects(resp, reverse("password_change_done"))
        self.client.post(reverse("logout"))

        # Password reset via token
        resp = self.client.post(
            reverse("password_reset"), {"email": "student1_new@medved.local"}
        )
        self.assertRedirects(resp, reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        body = mail.outbox[0].body
        reset_path = [line for line in body.splitlines() if "/reset/" in line][0].split(
            "testserver"
        )[1]
        resp = self.client.get(reset_path, follow=True)
        self.assertEqual(resp.status_code, 200)
        reset_pass = "Reset-Medved-pass-7788"
        resp = self.client.post(
            resp.request["PATH_INFO"],
            {"new_password1": reset_pass, "new_password2": reset_pass},
        )
        self.assertRedirects(resp, reverse("password_reset_complete"))
        self.assertTrue(
            self.client.login(username=self.student.username, password=reset_pass)
        )

    def test_anonymous_access_and_post_logout(self):
        for url in [
            reverse("dashboard"),
            reverse("student_dashboard"),
            reverse("faculty_dashboard"),
            reverse("admin_dashboard"),
            reverse("account_profile"),
            reverse("faculty_apply"),
        ]:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 302)
            self.assertIn(reverse("login"), resp.url)
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)
