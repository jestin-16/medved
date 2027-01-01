"""Regression tests for MEDVED Phase 1 stabilization, integrity, and pilot readiness."""

import datetime
import json

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db.models.deletion import ProtectedError
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .assistant import answer_query
from .models import (
    Attempt,
    Course,
    CourseResource,
    Lesson,
    LessonProgress,
    OfflineSyncEvent,
    Question,
    Simulation,
    SimulationAttempt,
    SimulationChoice,
    SimulationStep,
)
from .roles import ensure_faculty_group
from .services.analytics import compute_faculty_analytics
from .services.resources import validate_resource_file
from .services.scoring import validate_and_score_simulation

User = get_user_model()


class SimulationStabilizationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.pw = "Medved-Stab-9012!"
        cls.faculty = User.objects.create_user(
            "stab_fac", "sf@medved.local", cls.pw, is_staff=True
        )
        cls.faculty.groups.add(ensure_faculty_group())
        cls.other_faculty = User.objects.create_user(
            "stab_other_fac", "sof@medved.local", cls.pw, is_staff=True
        )
        cls.other_faculty.groups.add(ensure_faculty_group())
        cls.student = User.objects.create_user("stab_stu", "ss@medved.local", cls.pw)
        cls.course = Course.objects.create(
            title="Stabilization Cardiology",
            instructor=cls.faculty,
            open_enrolment=False,
        )
        cls.course.students.add(cls.student)

    def _build_branching_sim(self, title="Mutually Exclusive Case", published=False):
        sim = Simulation.objects.create(
            course=self.course,
            title=title,
            overview="Branching test scenario",
            published=published,
            public_sample=True,
        )
        s1 = SimulationStep.objects.create(
            simulation=sim, step_order=1, title="Start", prompt="Pick path"
        )
        s_a = SimulationStep.objects.create(
            simulation=sim, step_order=2, title="Path A", prompt="Step A"
        )
        s_b = SimulationStep.objects.create(
            simulation=sim, step_order=3, title="Path B", prompt="Step B"
        )
        end = SimulationStep.objects.create(
            simulation=sim, step_order=4, title="End", prompt="Finished", is_terminal=True
        )
        # Path A: 5 + 1 = 6; Path B: 2 + 10 = 12 (naive sum was max(5,2)+1+10 = 16!)
        SimulationChoice.objects.create(
            step=s1, label="Choose A", next_step=s_a, points=5, feedback="A", is_optimal=False
        )
        SimulationChoice.objects.create(
            step=s1, label="Choose B", next_step=s_b, points=2, feedback="B", is_optimal=True
        )
        SimulationChoice.objects.create(
            step=s_a, label="Finish A", next_step=end, points=1, feedback="End A"
        )
        SimulationChoice.objects.create(
            step=s_b, label="Finish B", next_step=end, points=10, feedback="End B", is_optimal=True
        )
        return sim, s1, s_a, s_b, end

    def test_chart_panels_are_optional_escaped_and_step_scoped(self):
        sim, start, next_step, _, _ = self._build_branching_sim(published=True)
        play = reverse("simulation_play", args=[sim.pk])
        self.assertNotContains(self.client.get(play), "case-chart")
        next_step.chart_tabs = {"labs": "Later result"}
        next_step.save()
        self.client.force_login(self.faculty)
        edit = reverse("faculty_simulation_step_edit", args=[start.pk])
        data = {
            "title": start.title, "step_order": 1, "prompt": start.prompt,
            "chart_history": "Fictional <script>example</script>", "chart_exam": "Exam note",
            "chart_labs": "  ", "chart_imaging": "Diagram", "media_url": "https://example.org/demo",
        }
        self.assertContains(self.client.get(edit), "Never enter real patient")
        self.assertEqual(self.client.post(edit, data).status_code, 302)
        start.refresh_from_db()
        self.assertEqual([k for k, _ in start.chart_panels], ["history", "exam", "imaging"])
        self.assertContains(self.client.get(edit), "Exam note")
        self.client.logout()
        page = self.client.get(play)
        self.assertContains(page, "Fictional &lt;script&gt;example&lt;/script&gt;")
        self.assertContains(page, 'href="https://example.org/demo"')
        self.assertNotContains(page, "Later result")
        self.assertEqual(validate_and_score_simulation(sim).max_score, 12)
        self.client.post(play, {"choice_id": start.choices.get(next_step=next_step).pk})
        self.assertContains(self.client.get(play), "Later result")
        self.assertNotContains(self.client.get(play), "Exam note")

    def test_chart_rejects_untrusted_links_and_invalid_sections(self):
        sim, start, *_ = self._build_branching_sim(published=True)
        self.client.force_login(self.faculty)
        edit = reverse("faculty_simulation_step_edit", args=[start.pk])
        for url in ("javascript:alert(1)", "http://example.org/asset"):
            response = self.client.post(edit, {
                "title": start.title, "step_order": 1, "prompt": start.prompt, "media_url": url,
            })
            self.assertIn("media_url", response.context["form"].errors)
        for bad in ({"labs": 1}, {"exam": " "}, {"unknown": "text"}, {"history": "x"*3001}):
            start.chart_tabs = bad
            with self.assertRaises(ValidationError):
                start.full_clean()
        start.media_url = "javascript:alert(1)"
        start.save()
        self.assertNotContains(self.client.get(reverse("simulation_play", args=[sim.pk])), "case-chart")

    def test_branching_max_score_and_unreachable_exclusion(self):
        sim, s1, s_a, s_b, end = self._build_branching_sim()
        res = validate_and_score_simulation(sim)
        self.assertTrue(res.valid)
        self.assertEqual(res.max_score, 12)

        # Add an unreachable step with huge points — must be flagged and excluded from score
        orphan = SimulationStep.objects.create(
            simulation=sim, step_order=5, title="Orphan", prompt="Hidden"
        )
        SimulationChoice.objects.create(
            step=orphan, label="Huge", next_step=end, points=99, feedback="Nope"
        )
        res2 = validate_and_score_simulation(sim)
        self.assertFalse(res2.valid)
        self.assertEqual(res2.max_score, 12)
        self.assertIn(orphan.pk, res2.unreachable_step_ids)
        self.assertTrue(any("unreachable" in e.lower() for e in res2.errors))

    def test_circular_incomplete_and_missing_destination_detection(self):
        # Empty simulation cannot be published
        empty = Simulation.objects.create(
            course=self.course, title="Empty Draft", overview="None", published=False
        )
        val_empty = validate_and_score_simulation(empty)
        self.assertFalse(val_empty.valid)

        # Faculty cannot publish invalid simulation via edit form
        self.client.force_login(self.faculty)
        resp = self.client.post(
            reverse("faculty_simulation_edit", args=[empty.pk]),
            {
                "form_kind": "sim",
                "title": "Empty Draft",
                "discipline": "medicine",
                "mode": Simulation.MODE_CASE,
                "atlas_topic": "",
                "overview": "None",
                "patient_context": "",
                "learning_objectives": "",
                "published": "on",
            },
        )
        self.assertEqual(resp.status_code, 200)
        empty.refresh_from_db()
        self.assertFalse(empty.published)
        self.assertContains(resp, "Cannot publish simulation")

        # Circular branch detected
        cyc = Simulation.objects.create(
            course=self.course, title="Cyclic Draft", overview="Loop"
        )
        c1 = SimulationStep.objects.create(
            simulation=cyc, step_order=1, title="Loop 1", prompt="P1"
        )
        c2 = SimulationStep.objects.create(
            simulation=cyc, step_order=2, title="Loop 2", prompt="P2"
        )
        c_end = SimulationStep.objects.create(
            simulation=cyc, step_order=3, title="Outcome", prompt="Done", is_terminal=True
        )
        SimulationChoice.objects.create(
            step=c1, label="To 2", next_step=c2, points=1, feedback="f"
        )
        SimulationChoice.objects.create(
            step=c2, label="Back to 1", next_step=c1, points=1, feedback="f"
        )
        SimulationChoice.objects.create(
            step=c2, label="Finish", next_step=c_end, points=2, feedback="f"
        )
        val_cyc = validate_and_score_simulation(cyc)
        self.assertFalse(val_cyc.valid)
        self.assertTrue(any("circular" in e.lower() for e in val_cyc.errors))
        self.assertEqual(val_cyc.max_score, 3)

        # Missing choice destination detected
        dangling = Simulation.objects.create(
            course=self.course, title="Dangling Draft", overview="Missing dest"
        )
        d1 = SimulationStep.objects.create(
            simulation=dangling, step_order=1, title="Start", prompt="P1"
        )
        SimulationChoice.objects.create(
            step=d1, label="Nowhere", next_step=None, points=2, feedback="f"
        )
        val_dang = validate_and_score_simulation(dangling)
        self.assertFalse(val_dang.valid)
        self.assertTrue(any("missing a destination" in e.lower() for e in val_dang.errors))
        self.assertTrue(any("outcome step" in e.lower() for e in val_dang.errors))

    def test_archive_restore_protect_delete_and_history_preservation(self):
        sim, s1, s_a, s_b, end = self._build_branching_sim(
            title="Archivable Case", published=True
        )
        ch_b = s1.choices.get(next_step=s_b)
        ch_end = s_b.choices.get(next_step=end)

        # Student completes the simulation
        self.client.force_login(self.student)
        self.client.get(reverse("simulation_play", args=[sim.pk]))
        self.client.post(reverse("simulation_play", args=[sim.pk]), {"choice_id": ch_b.pk})
        self.client.post(reverse("simulation_play", args=[sim.pk]), {"choice_id": ch_end.pk})
        attempt = SimulationAttempt.objects.get(student=self.student, simulation=sim)
        self.assertTrue(attempt.completed)
        self.assertEqual(attempt.score, 12)
        self.assertEqual(attempt.max_score, 12)
        self.assertEqual(attempt.simulation_title_snapshot, "Archivable Case")

        # Database PROTECT prevents cascading deletion even at ORM layer
        with self.assertRaises(ProtectedError):
            sim.delete()

        # Other faculty cannot archive or restore
        self.client.force_login(self.other_faculty)
        self.assertEqual(
            self.client.post(reverse("faculty_simulation_archive", args=[sim.pk])).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(reverse("faculty_simulation_restore", args=[sim.pk])).status_code,
            404,
        )

        # Owning faculty archives simulation (follow=True consumes faculty flash message)
        self.client.force_login(self.faculty)
        self.client.post(
            reverse("faculty_simulation_archive", args=[sim.pk]), follow=True
        )
        sim.refresh_from_db()
        self.assertTrue(sim.is_archived)
        self.assertIsNotNone(sim.archived_at)
        self.assertEqual(sim.archived_by, self.faculty)

        # Hidden from active student listings & blocked from starting new attempts, but past debrief remains accessible
        self.client.force_login(self.student)
        sim_list_resp = self.client.get(reverse("simulations"))
        self.assertEqual(sim_list_resp.context["rows"], [])
        self.assertNotContains(sim_list_resp, "Archivable Case")
        self.assertEqual(
            self.client.get(reverse("simulation_detail", args=[sim.pk])).status_code, 404
        )
        self.assertEqual(
            self.client.get(reverse("simulation_play", args=[sim.pk])).status_code, 404
        )
        debrief = self.client.get(reverse("simulation_attempt_detail", args=[attempt.pk]))
        self.assertEqual(debrief.status_code, 200)
        self.assertContains(debrief, "Scenario score: 12 of 12")
        self.assertContains(self.client.get(reverse("student_dashboard")), "Archived")

        # Faculty sees archived simulation on dashboard and can restore it
        self.client.force_login(self.faculty)
        self.assertContains(self.client.get(reverse("faculty_dashboard")), "Archived simulations")
        self.client.post(reverse("faculty_simulation_restore", args=[sim.pk]))
        sim.refresh_from_db()
        self.assertFalse(sim.is_archived)
        self.assertIsNone(sim.archived_at)
        self.assertIsNone(sim.archived_by)

        # Unused draft CAN be permanently deleted
        draft = Simulation.objects.create(
            course=self.course, title="Disposable Draft", overview="Unused"
        )
        self.client.post(reverse("faculty_simulation_delete", args=[draft.pk]))
        self.assertFalse(Simulation.objects.filter(pk=draft.pk).exists())

    def test_duplicate_submit_restart_guest_consistency_and_content_edits(self):
        sim, s1, s_a, s_b, end = self._build_branching_sim(
            title="Play Integrity Case", published=True
        )
        ch_b = s1.choices.get(next_step=s_b)
        ch_end = s_b.choices.get(next_step=end)

        # Guest plays and gets identical max score (12) and feedback banner
        guest_page = self.client.get(reverse("simulation_play", args=[sim.pk]))
        self.assertContains(guest_page, "Score: 0/12")
        self.client.post(
            reverse("simulation_play", args=[sim.pk]),
            {
                "choice_id": ch_b.pk,
                "expected_step_id": s1.pk,
                "expected_seq": 0,
            },
        )
        step2_page = self.client.get(reverse("simulation_play", args=[sim.pk]))
        self.assertContains(step2_page, "Previous decision feedback (Start)")
        # Duplicate replay of step 1 choice does not award extra points
        self.client.post(
            reverse("simulation_play", args=[sim.pk]),
            {"choice_id": ch_b.pk, "expected_step_id": s1.pk, "expected_seq": 0},
        )
        guest_state = self.client.session[f"sim_{sim.pk}"]
        self.assertEqual(guest_state["score"], 2)
        self.assertEqual(len(guest_state["history"]), 1)

        # Authenticated student starts, double-submits, restarts cleanly
        self.client.force_login(self.student)
        self.client.get(reverse("simulation_play", args=[sim.pk]))
        att1 = SimulationAttempt.objects.get(student=self.student, simulation=sim)
        self.client.post(
            reverse("simulation_play", args=[sim.pk]),
            {
                "attempt_id": att1.pk,
                "choice_id": ch_b.pk,
                "expected_step_id": s1.pk,
                "expected_seq": 0,
            },
        )
        # Replaying exact same POST does not award duplicate points
        self.client.post(
            reverse("simulation_play", args=[sim.pk]),
            {
                "attempt_id": att1.pk,
                "choice_id": ch_b.pk,
                "expected_step_id": s1.pk,
                "expected_seq": 0,
            },
        )
        att1.refresh_from_db()
        self.assertEqual(att1.score, 2)
        self.assertEqual(len(att1.history), 1)

        # Faculty deletes the step the student is currently on — safe recovery prompt!
        self.client.force_login(self.faculty)
        self.client.post(reverse("faculty_simulation_step_delete", args=[s_b.pk]))
        sim.refresh_from_db()
        self.assertGreater(sim.content_version, 1)

        self.client.force_login(self.student)
        stale_resp = self.client.get(reverse("simulation_play", args=[sim.pk]))
        self.assertEqual(stale_resp.status_code, 200)
        self.assertContains(stale_resp, "cannot continue on the edited step")

        # Restart marks old attempt abandoned and starts a fresh attempt cleanly
        self.client.post(reverse("simulation_play", args=[sim.pk]), {"restart": "1"})
        att1.refresh_from_db()
        self.assertTrue(att1.is_abandoned)
        att2 = SimulationAttempt.objects.get(
            student=self.student, simulation=sim, is_abandoned=False, completed=False
        )
        self.assertNotEqual(att1.pk, att2.pk)
        self.assertEqual(att2.score, 0)

        # Faculty preview plays without saving a SimulationAttempt
        before_count = SimulationAttempt.objects.count()
        self.client.force_login(self.faculty)
        preview = self.client.get(f"{reverse('simulation_play', args=[sim.pk])}?preview=1")
        self.assertContains(preview, "Faculty preview mode")
        self.assertEqual(SimulationAttempt.objects.count(), before_count)


class AnalyticsStabilizationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.faculty = User.objects.create_user(
            "an_fac", "af@medved.local", "pw-123456!", is_staff=True
        )
        cls.faculty.groups.add(ensure_faculty_group())
        cls.s1 = User.objects.create_user("an_s1", "as1@medved.local", "pw-123456!")
        cls.s2 = User.objects.create_user("an_s2", "as2@medved.local", "pw-123456!")
        cls.former = User.objects.create_user("an_former", "afr@medved.local", "pw-123456!")
        cls.course = Course.objects.create(title="Cohort Course", instructor=cls.faculty)
        cls.empty_course = Course.objects.create(title="Empty Course", instructor=cls.faculty)
        cls.course.students.add(cls.s1, cls.s2)

        cls.pub1 = Lesson.objects.create(
            course=cls.course, title="Pub 1", body="Body", published=True
        )
        cls.draft = Lesson.objects.create(
            course=cls.course, title="Draft 1", body="Body", published=False
        )

        # Active student s1 completed pub1 AND draft (draft shouldn't count!)
        LessonProgress.objects.create(student=cls.s1, lesson=cls.pub1, completed=True)
        LessonProgress.objects.create(student=cls.s1, lesson=cls.draft, completed=True)
        # Former (removed) student completed pub1 — MUST NOT push completion above 100%!
        LessonProgress.objects.create(student=cls.former, lesson=cls.pub1, completed=True)
        LessonProgress.objects.create(student=cls.s2, lesson=cls.pub1, completed=False)

        # Quiz attempts: s1 takes twice (50% then 100%); former took once (0%)
        Attempt.objects.create(
            student=cls.s1,
            lesson=cls.pub1,
            score=1,
            answers=[
                {"objective": "Obj A", "passed": True},
                {"objective": "Obj B", "passed": False},
            ],
        )
        Attempt.objects.create(
            student=cls.s1,
            lesson=cls.pub1,
            score=2,
            answers=[
                {"objective": "Obj A", "passed": True},
                {"objective": "Obj B", "passed": True},
            ],
        )
        Attempt.objects.create(
            student=cls.former,
            lesson=cls.pub1,
            score=0,
            answers=[
                {"objective": "Obj A", "passed": False},
                {"objective": "Obj B", "passed": False},
            ],
        )

    def test_completion_excludes_removed_students_and_drafts(self):
        data = compute_faculty_analytics(self.faculty)
        by_title = {m["course"].title: m for m in data["course_metrics"]}

        cohort = by_title["Cohort Course"]
        self.assertEqual(cohort["students"], 2)
        self.assertEqual(cohort["published"], 1)
        self.assertEqual(cohort["completed_pairs"], 1)
        self.assertEqual(cohort["possible_pairs"], 2)
        self.assertEqual(cohort["completion_pct"], 50)
        self.assertEqual(cohort["former_students"], 1)
        self.assertEqual(cohort["historical_completed_pairs"], 1)

        empty = by_title["Empty Course"]
        self.assertEqual(empty["completion_pct"], 0)
        self.assertEqual(empty["possible_pairs"], 0)

        # Remove s2 -> only s1 left, completion is 100% (NOT 200% even with former completed!)
        self.course.students.remove(self.s2)
        data2 = compute_faculty_analytics(self.faculty)
        cohort2 = {m["course"].title: m for m in data2["course_metrics"]}["Cohort Course"]
        self.assertEqual(cohort2["completion_pct"], 100)
        self.assertEqual(cohort2["completed_pairs"], 1)
        self.assertEqual(cohort2["possible_pairs"], 1)
        self.assertEqual(cohort2["former_students"], 2)  # former + removed s2
        self.assertEqual(cohort2["historical_completed_pairs"], 1)

        # Lesson stats cleanly distinguish current cohort vs all-time historical
        ls = data2["lesson_stats"][0]
        self.assertEqual(ls["current_students"], 1)
        self.assertEqual(ls["former_students"], 1)
        self.assertEqual(ls["current_first_avg"], 50)
        self.assertEqual(ls["current_retake_avg"], 100)
        self.assertEqual(ls["first_avg"], 25)  # avg(50, 0)
        self.assertEqual(ls["retake_avg"], 100)

        # Endpoint renders cleanly with constant O(1) queries regardless of course/sim count
        self.client.force_login(self.faculty)
        with self.assertNumQueries(11):
            resp = self.client.get(reverse("faculty_analytics"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Historical records preserved")

        # With simulations present, adding more courses/simulations does NOT add extra queries (no N+1)
        sim1 = Simulation.objects.create(course=self.course, title="Sim One", overview="O")
        with self.assertNumQueries(12):
            self.client.get(reverse("faculty_analytics"))
        extra_course = Course.objects.create(title="Extra Course", instructor=self.faculty)
        Simulation.objects.create(course=extra_course, title="Sim Two", overview="O")
        with self.assertNumQueries(12):
            self.client.get(reverse("faculty_analytics"))
        self.assertIsNotNone(sim1.pk)


class ResourceStabilizationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.fac1 = User.objects.create_user(
            "res_f1", "rf1@medved.local", "pw-123456!", is_staff=True
        )
        cls.fac1.groups.add(ensure_faculty_group())
        cls.fac2 = User.objects.create_user(
            "res_f2", "rf2@medved.local", "pw-123456!", is_staff=True
        )
        cls.fac2.groups.add(ensure_faculty_group())
        cls.student = User.objects.create_user("res_s", "rs@medved.local", "pw-123456!")
        cls.other = User.objects.create_user("res_o", "ro@medved.local", "pw-123456!")

        cls.c1 = Course.objects.create(title="Course One", instructor=cls.fac1)
        cls.c2 = Course.objects.create(title="Course Two", instructor=cls.fac2)
        cls.c1.students.add(cls.student)
        cls.l1_pub = Lesson.objects.create(
            course=cls.c1, title="Public Sample L1", atlas_topic="heart", published=True, public_sample=True, body="Heart sample"
        )
        cls.l1_draft = Lesson.objects.create(
            course=cls.c1, title="Draft L1", atlas_topic="heart", published=False, public_sample=False, body="Secret draft"
        )
        cls.l2 = Lesson.objects.create(
            course=cls.c2, title="Course Two Lesson", published=True, body="Other course"
        )

    def test_cross_course_rejection_lesson_filter_api_and_file_validation(self):
        self.client.force_login(self.fac1)
        # Cross-course lesson on create is rejected
        resp = self.client.post(
            reverse("faculty_resources"),
            {
                "course": self.c1.pk,
                "lesson": self.l2.pk,
                "atlas_topic": "heart",
                "title": "Cross-course exploit",
                "resource_type": CourseResource.KIND_NOTE,
                "visibility": CourseResource.VISIBILITY_ENROLLED,
                "summary": "s",
                "content": "c",
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(CourseResource.objects.filter(title="Cross-course exploit").exists())

        # Draft lesson resource cannot be marked public
        resp_pub = self.client.post(
            reverse("faculty_resources"),
            {
                "course": self.c1.pk,
                "lesson": self.l1_draft.pk,
                "atlas_topic": "heart",
                "title": "Unpublished Public Leak",
                "resource_type": CourseResource.KIND_NOTE,
                "visibility": CourseResource.VISIBILITY_PUBLIC,
                "summary": "s",
                "content": "c",
            },
        )
        self.assertEqual(resp_pub.status_code, 200)
        self.assertFalse(CourseResource.objects.filter(title="Unpublished Public Leak").exists())

        # Lesson filter API scopes strictly to owned course
        api = self.client.get(
            reverse("faculty_resource_lessons_api"), {"course_id": self.c1.pk}
        ).json()
        self.assertEqual({l["id"] for l in api["lessons"]}, {self.l1_pub.pk, self.l1_draft.pk})
        api_other = self.client.get(
            reverse("faculty_resource_lessons_api"), {"course_id": self.c2.pk}
        ).json()
        self.assertEqual(api_other["lessons"], [])

        # Upload validation blocks HTML/SVG/oversized files
        with self.assertRaises(ValidationError):
            validate_resource_file(SimpleUploadedFile("evil.html", b"<script>alert(1)</script>"))
        with self.assertRaises(ValidationError):
            validate_resource_file(SimpleUploadedFile("icon.svg", b"<svg></svg>"))
        with override_settings(MAX_RESOURCE_UPLOAD_BYTES=10):
            with self.assertRaises(ValidationError):
                validate_resource_file(SimpleUploadedFile("big.txt", b"0123456789012345"))

        # Disallowed upload rejected via HTTP form
        bad_up = self.client.post(
            reverse("faculty_resources"),
            {
                "course": self.c1.pk,
                "title": "Bad HTML",
                "resource_type": CourseResource.KIND_DOCUMENT,
                "visibility": CourseResource.VISIBILITY_ENROLLED,
                "file": SimpleUploadedFile("xss.html", b"<b>xss</b>"),
            },
        )
        self.assertEqual(bad_up.status_code, 200)
        self.assertFalse(CourseResource.objects.filter(title="Bad HTML").exists())

    def test_visibility_consistency_across_lesson_download_atlas_and_rag(self):
        # Even if DB is directly forced to visibility='public' on a draft lesson, access rules keep it private!
        draft_res = CourseResource.objects.create(
            course=self.c1,
            lesson=self.l1_draft,
            atlas_topic="heart",
            title="Draft Secret Handout",
            resource_type=CourseResource.KIND_DOCUMENT,
            visibility=CourseResource.VISIBILITY_PUBLIC,
            content="classifiedventricularsecret",
            file=SimpleUploadedFile("secret.txt", b"classifiedventricularsecret"),
            approved_for_ai=True,
        )
        enrolled_res = CourseResource.objects.create(
            course=self.c1,
            lesson=self.l1_pub,
            atlas_topic="heart",
            title="Enrolled Only Handout",
            resource_type=CourseResource.KIND_DOCUMENT,
            visibility=CourseResource.VISIBILITY_ENROLLED,
            content="enrolledonlycardiacfact",
            file=SimpleUploadedFile("enrolled.csv", b"col1,col2\na,b\n"),
            approved_for_ai=True,
        )
        public_res = CourseResource.objects.create(
            course=self.c1,
            lesson=self.l1_pub,
            atlas_topic="heart",
            title="Open Heart Overview",
            resource_type=CourseResource.KIND_DOCUMENT,
            visibility=CourseResource.VISIBILITY_PUBLIC,
            content="openheartpublicguide",
            file=SimpleUploadedFile("open.txt", b"openheartpublicguide"),
            approved_for_ai=True,
        )

        # Anonymous guest sees ONLY public_res across lesson, download, atlas API, and AI RAG
        lesson_resp = self.client.get(reverse("lesson", args=[self.l1_pub.pk]))
        self.assertContains(lesson_resp, "Open Heart Overview")
        self.assertNotContains(lesson_resp, "Enrolled Only Handout")
        self.assertNotContains(lesson_resp, "Draft Secret Handout")

        self.assertEqual(self.client.get(reverse("resource_download", args=[draft_res.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("resource_download", args=[enrolled_res.pk])).status_code, 404)
        pub_dl = self.client.get(reverse("resource_download", args=[public_res.pk]))
        self.assertEqual(pub_dl.status_code, 200)
        self.assertEqual(pub_dl["X-Content-Type-Options"], "nosniff")

        atlas_guest = self.client.get(reverse("atlas_resources_api"), {"topic": "heart"}).json()
        titles_guest = {r["title"] for r in atlas_guest["resources"]}
        self.assertIn("Open Heart Overview", titles_guest)
        self.assertNotIn("Enrolled Only Handout", titles_guest)
        self.assertNotIn("Draft Secret Handout", titles_guest)

        rag_guest = answer_query(None, "classifiedventricularsecret")
        self.assertFalse(rag_guest["sufficient"])
        rag_guest2 = answer_query(None, "enrolledonlycardiacfact")
        self.assertFalse(rag_guest2["sufficient"])
        rag_guest3 = answer_query(None, "openheartpublicguide")
        self.assertTrue(rag_guest3["sufficient"])

        # Enrolled student gets enrolled_res (as attachment + private cache header) + public_res, NOT draft_res
        self.client.force_login(self.student)
        enr_dl = self.client.get(reverse("resource_download", args=[enrolled_res.pk]))
        self.assertEqual(enr_dl.status_code, 200)
        self.assertIn("attachment", enr_dl["Content-Disposition"])
        self.assertIn("no-store", enr_dl["Cache-Control"])
        self.assertEqual(self.client.get(reverse("resource_download", args=[draft_res.pk])).status_code, 404)


class OfflineAndHealthTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.fac = User.objects.create_user(
            "off_f", "of@medved.local", "pw-123456!", is_staff=True
        )
        cls.fac.groups.add(ensure_faculty_group())
        cls.student = User.objects.create_user("off_s", "os@medved.local", "pw-123456!")
        cls.course = Course.objects.create(title="Offline Course", instructor=cls.fac)
        cls.course.students.add(cls.student)
        cls.reading_lesson = Lesson.objects.create(
            course=cls.course, title="Reading Only", body="Study offline text", published=True
        )
        cls.quiz_lesson = Lesson.objects.create(
            course=cls.course, title="Graded Lesson", body="Requires quiz", published=True
        )
        Question.objects.create(
            lesson=cls.quiz_lesson,
            objective="Test",
            prompt="Q?",
            option_a="A",
            option_b="B",
            option_c="C",
            correct="A",
            explanation="Exp",
        )

    def test_health_endpoint_and_offline_content_isolation(self):
        health = self.client.get(reverse("health_check"))
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json(), {"status": "ok", "database": "ok"})

        # Unauthenticated cannot fetch private offline content
        self.assertEqual(
            self.client.get(reverse("lesson_offline_content", args=[self.reading_lesson.pk])).status_code,
            404,
        )
        # Enrolled student gets stripped lesson HTML without personal account/dashboard details
        self.client.force_login(self.student)
        resp = self.client.get(reverse("lesson_offline_content", args=[self.reading_lesson.pk]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Reading Only")
        self.assertNotContains(resp, "account-pill")
        self.assertNotContains(resp, "csrfmiddlewaretoken")

    def test_offline_sync_401_batching_dedup_stale_and_quiz_gate(self):
        # Anonymous / expired session returns JSON 401 (never 302 login HTML!)
        unauth = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps({"items": []}),
            content_type="application/json",
        )
        self.assertEqual(unauth.status_code, 401)
        self.assertEqual(unauth.json()["code"], "auth_required")

        self.client.force_login(self.student)
        now = timezone.now()

        # Quiz gate prevents marking graded lesson completed without an Attempt
        quiz_sync = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "client_event_id": "evt-quiz-bypass",
                            "lesson_id": self.quiz_lesson.pk,
                            "completed": True,
                            "client_timestamp": now.isoformat(),
                        }
                    ]
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(quiz_sync.status_code, 200)
        self.assertEqual(quiz_sync.json()["skipped"][0]["reason"], "quiz_required")
        self.assertFalse(
            LessonProgress.objects.filter(student=self.student, lesson=self.quiz_lesson).exists()
        )

        # Duplicate event protection & stale timestamp resolution
        first = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "client_event_id": "evt-read-1",
                            "lesson_id": self.reading_lesson.pk,
                            "completed": True,
                            "client_timestamp": now.isoformat(),
                        }
                    ]
                }
            ),
            content_type="application/json",
        ).json()
        self.assertEqual(len(first["synced"]), 1)
        self.assertEqual(first["synced"][0]["client_event_id"], "evt-read-1")

        dup = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "client_event_id": "evt-read-1",
                            "lesson_id": self.reading_lesson.pk,
                            "completed": False,
                            "client_timestamp": (now + datetime.timedelta(minutes=5)).isoformat(),
                        }
                    ]
                }
            ),
            content_type="application/json",
        ).json()
        self.assertEqual(dup["skipped"][0]["reason"], "duplicate_event")
        self.assertTrue(
            LessonProgress.objects.get(student=self.student, lesson=self.reading_lesson).completed
        )

        stale = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "client_event_id": "evt-read-stale",
                            "lesson_id": self.reading_lesson.pk,
                            "completed": False,
                            "client_timestamp": (now - datetime.timedelta(hours=1)).isoformat(),
                        }
                    ]
                }
            ),
            content_type="application/json",
        ).json()
        self.assertEqual(stale["skipped"][0]["reason"], "stale_event")
        self.assertTrue(
            LessonProgress.objects.get(student=self.student, lesson=self.reading_lesson).completed
        )

        # >50 items queue: server enforces batch of 50 cleanly and returns remaining count
        batch_items = [
            {
                "client_event_id": f"evt-bulk-{i}",
                "lesson_id": self.reading_lesson.pk,
                "completed": True,
                "client_timestamp": (now + datetime.timedelta(seconds=i + 1)).isoformat(),
            }
            for i in range(65)
        ]
        bulk1 = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps({"items": batch_items}),
            content_type="application/json",
        ).json()
        self.assertEqual(len(bulk1["synced"]), 50)
        self.assertEqual(bulk1["remaining_in_request"], 15)
        bulk2 = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps({"items": batch_items[50:]}),
            content_type="application/json",
        ).json()
        self.assertEqual(len(bulk2["synced"]), 15)
        self.assertEqual(bulk2["remaining_in_request"], 0)
        self.assertEqual(
            OfflineSyncEvent.objects.filter(
                user=self.student, client_event_id__startswith="evt-bulk-"
            ).count(),
            65,
        )

        # Service worker includes account-scoped cache prefix and purge handler
        sw = self.client.get(reverse("service_worker"))
        self.assertIn(b"medved-shell-v3", sw.content)
        self.assertIn(b"medved-offline-lessons-v2:", sw.content)
        self.assertIn(b"CLEAR_PRIVATE_CACHE", sw.content)
        self.assertIn(b"SET_SCOPE", sw.content)
        self.assertIn(b"offline-content", sw.content)
