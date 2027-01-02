"""Comprehensive tests for MBBS-044 formative OSCE/OSPE practical stations."""

import struct
import zlib
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import (
    Attempt,
    Competency,
    Course,
    Lesson,
    LessonProgress,
    PracticalStation,
    PracticalStationVersion,
    PracticeSetAttempt,
    Question,
    RevisionCardState,
    RubricSubmission,
    SimulationAttempt,
    StationAttempt,
    StationFacultyReview,
)
from .roles import ensure_faculty_group, user_can_access_next
from unittest.mock import patch

from .services.stations import (
    finish_station_attempt,
    make_station_edit_token,
    start_or_resume_station_attempt,
)


def _make_png(color=(20, 100, 140), w=48, h=36):
    def chunk(tag, data):
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    raw = b"".join(b"\x00" + bytes(color) * w for _ in range(h))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw))
        + chunk(b"IEND", b"")
    )


class PracticalStationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Empty curriculum database: ZERO Competency/Edition rows required!
        users = get_user_model().objects
        cls.fac = users.create_user("fac-st", is_staff=True)
        cls.other_fac = users.create_user("other-fac-st", is_staff=True)
        ensure_faculty_group().user_set.add(cls.fac, cls.other_fac)
        cls.s1 = users.create_user("s1-st")
        cls.s2 = users.create_user("s2-st")
        cls.outsider = users.create_user("outsider-st")

        cls.course = Course.objects.create(title="Station Test Course", instructor=cls.fac)
        cls.course.students.add(cls.s1, cls.s2)
        cls.other_course = Course.objects.create(title="Other Course", instructor=cls.other_fac)
        cls.lesson = Lesson.objects.create(
            course=cls.course,
            title="Shape Ordering Lesson",
            body="Nonclinical synthetic lesson.",
            published=True,
            public_sample=True,
        )
        cls.diagram_q = Question(
            lesson=cls.lesson,
            question_type=Question.TYPE_MCQ,
            objective="Synthetic shapes",
            prompt="Which shape is numbered 1?",
            option_a="Square",
            option_b="Circle",
            option_c="Triangle",
            correct="A",
            image_alt="Fictional numbered shape diagram",
            explanation="Square is 1.",
        )
        cls.diagram_q.image.save("shapes.png", ContentFile(_make_png()), save=True)
        cls.other_lesson = Lesson.objects.create(
            course=cls.other_course, title="Other Lesson", body="Other", published=True
        )
        cls.other_q = Question(
            lesson=cls.other_lesson,
            question_type=Question.TYPE_MCQ,
            objective="Other",
            prompt="Other?",
            option_a="A",
            option_b="B",
            option_c="C",
            correct="A",
            image_alt="Other diagram",
            explanation="Other.",
        )
        cls.other_q.image.save("other.png", ContentFile(_make_png((120, 40, 40))), save=True)

        cls.valid_payload = {
            "title": "Fictional Shape Sequence",
            "station_type": "ospe",
            "duration_minutes": 4,
            "instructions": "Identify the numbered shapes and note their order.",
            "sections_text": "Identify shapes | List shapes 1 to 3.\nRecord order | State ascending order.",
            "checklist_text": (
                "1 | Named all three fictional shapes | Check spelling\n"
                "2 | Recorded order correctly from 1 to 3"
            ),
            "debrief": "VERSION_1_DEBRIEF_SECRET: Order is square, circle, triangle.",
            "diagram_question": cls.diagram_q.pk,
            "diagram_alt": "Synthetic diagram showing three numbered shapes",
            "keep_existing_diagram": "",
        }
        cls.fac_list_url = reverse("faculty_lesson_stations", args=[cls.lesson.pk])
        cls.student_list_url = reverse("lesson_stations", args=[cls.lesson.pk])

    def _create_draft(self, overrides=None):
        self.client.force_login(self.fac)
        data = {**self.valid_payload, **(overrides or {})}
        resp = self.client.post(self.fac_list_url, data)
        self.assertEqual(resp.status_code, 302)
        return PracticalStation.objects.order_by("-pk").first()

    def _publish(self, station):
        self.client.force_login(self.fac)
        station.refresh_from_db()
        latest = station.versions.order_by("-version_number", "-pk").first()
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])
        resp = self.client.post(
            edit_url,
            {"version_token": make_station_edit_token(station, latest), "action": "publish"},
        )
        self.assertEqual(resp.status_code, 302)
        station.refresh_from_db()
        return station

    def test_works_with_empty_curriculum_db_and_validates_authoring_input(self):
        self.assertEqual(Competency.objects.count(), 0)
        self.client.force_login(self.fac)

        # Validation failures preserve user input and create zero stations
        for bad_overrides, expected_err in (
            ({"duration_minutes": 0}, "greater than or equal to 1"),
            ({"duration_minutes": 121}, "less than or equal to 120"),
            ({"sections_text": "   "}, "This field is required"),
            ({"checklist_text": "   "}, "This field is required"),
            ({"checklist_text": "9 | Missing section"}, "does not exist"),
            ({"checklist_text": "1 | Dup\n1 | dup"}, "duplicated"),
            ({"diagram_question": self.other_q.pk}, "valid choice"),
        ):
            with self.subTest(bad_overrides=bad_overrides):
                data = {**self.valid_payload, "title": "Preserved Title", **bad_overrides}
                resp = self.client.post(self.fac_list_url, data)
                self.assertEqual(resp.status_code, 200)
                self.assertContains(resp, "Preserved Title")
                self.assertContains(resp, expected_err)
        self.assertEqual(PracticalStation.objects.count(), 0)

        # Text-only station works cleanly without diagrams or competencies
        st = self._create_draft({"diagram_question": "", "diagram_alt": "", "station_type": "osce"})
        self.assertEqual(st.status, PracticalStation.STATUS_DRAFT)
        v1 = st.versions.get()
        self.assertFalse(bool(v1.diagram_image))
        self.assertEqual(len(v1.sections), 2)
        self.assertEqual(len(v1.checklist_items), 2)

    def test_draft_hidden_and_preview_never_creates_attempts(self):
        station = self._create_draft()
        v1 = station.versions.get()

        # Draft station link is NOT shown on student lesson page or stations list
        self.client.force_login(self.s1)
        self.assertNotContains(self.client.get(reverse("lesson", args=[self.lesson.pk])), self.student_list_url)
        self.assertNotContains(self.client.get(self.student_list_url), "Fictional Shape Sequence")
        # Student cannot start draft station via POST
        self.client.post(reverse("station_start", args=[station.pk]))
        self.assertEqual(StationAttempt.objects.count(), 0)
        # Student cannot view draft diagram image
        self.assertEqual(self.client.get(reverse("station_version_image", args=[v1.pk])).status_code, 404)

        # Instructor preview renders full content and debrief without creating attempts
        self.client.force_login(self.fac)
        preview = self.client.get(reverse("faculty_station_preview", args=[self.lesson.pk, station.pk]))
        self.assertEqual(preview.status_code, 200)
        self.assertContains(preview, "VERSION_1_DEBRIEF_SECRET")
        self.assertContains(preview, reverse("station_version_image", args=[v1.pk]))
        self.assertEqual(StationAttempt.objects.count(), 0)
        img_resp = self.client.get(reverse("station_version_image", args=[v1.pk]))
        self.assertEqual(img_resp.status_code, 200)
        self.assertIn("no-store", img_resp["Cache-Control"])
        self.assertTrue(b"".join(img_resp.streaming_content).startswith(b"\x89PNG"))
        if getattr(img_resp, "file_to_stream", None):
            img_resp.file_to_stream.close()

    def test_full_lifecycle_timer_refresh_expiry_retry_and_no_official_awards(self):
        station = self._publish(self._create_draft())
        v1 = station.published_version
        start_url = reverse("station_start", args=[station.pk])

        # GET on start URL is rejected (intentional POST required)
        self.client.force_login(self.s1)
        self.assertEqual(self.client.get(start_url).status_code, 405)

        # Lesson page links to practical stations
        self.assertContains(self.client.get(reverse("lesson", args=[self.lesson.pk])), self.student_list_url)

        # Start run #1 with controlled time
        t0 = timezone.now() - timedelta(minutes=2)
        att1, created = start_or_resume_station_attempt(self.s1, station, now=t0)
        self.assertTrue(created)
        orig_deadline = att1.deadline_at

        # Opening another tab / duplicate Start POST returns the SAME run and timer
        resp_dup = self.client.post(start_url)
        self.assertRedirects(resp_dup, reverse("station_attempt", args=[att1.pk]))
        self.assertEqual(StationAttempt.objects.filter(student=self.s1, station=station).count(), 1)
        att1.refresh_from_db()
        self.assertEqual(att1.deadline_at, orig_deadline)

        # Refresh run page: debrief MUST be hidden! Diagram accessible.
        run_page = self.client.get(reverse("station_attempt", args=[att1.pk]))
        self.assertEqual(run_page.status_code, 200)
        self.assertIn("no-store", run_page["Cache-Control"])
        self.assertNotContains(run_page, "VERSION_1_DEBRIEF_SECRET")
        self.assertContains(run_page, reverse("station_version_image", args=[v1.pk]))
        self.assertContains(run_page, 'aria-live="off"')

        # Early finish (1 min before deadline)
        att1, transitioned = finish_station_attempt(att1, now=t0 + timedelta(minutes=1, seconds=30))
        self.assertTrue(transitioned)
        self.assertFalse(att1.is_late)
        self.assertEqual(att1.elapsed_seconds, 90)

        # Duplicate finish is idempotent
        att1_dup, transitioned2 = finish_station_attempt(att1, now=t0 + timedelta(minutes=10))
        self.assertFalse(transitioned2)
        self.assertEqual(att1_dup.elapsed_seconds, 90)
        self.assertFalse(att1_dup.is_late)

        # Debrief STILL hidden on self-assessment page
        sa_url = reverse("station_self_assess", args=[att1.pk])
        sa_page = self.client.get(sa_url)
        self.assertEqual(sa_page.status_code, 200)
        self.assertNotContains(sa_page, "VERSION_1_DEBRIEF_SECRET")

        # Submit self-assessment -> reveals debrief, completed/missed counts
        resp = self.client.post(
            sa_url,
            {"item_item-1": "done", "item_item-2": "missed", "self_notes": "Need order practice"},
            follow=True,
        )
        self.assertContains(resp, "VERSION_1_DEBRIEF_SECRET")
        self.assertContains(resp, "1 of 2")
        self.assertContains(resp, "Need order practice")
        self.assertContains(resp, "No official grade")

        # Intentional retry starts run #2 and preserves run #1
        att2, created2 = start_or_resume_station_attempt(self.s1, station, now=t0 + timedelta(minutes=3))
        self.assertTrue(created2)
        self.assertNotEqual(att1.pk, att2.pk)
        # Finish run #2 AFTER deadline -> explicit late indicator
        att2, _ = finish_station_attempt(att2, now=att2.deadline_at + timedelta(seconds=45))
        self.assertTrue(att2.is_late)
        self.assertEqual(att2.elapsed_seconds, 4 * 60 + 45)
        self.client.post(
            reverse("station_self_assess", args=[att2.pk]),
            {"item_item-1": "done", "item_item-2": "done"},
        )
        late_page = self.client.get(reverse("station_result", args=[att2.pk]))
        self.assertContains(late_page, "Late practice")

        # HARD INVARIANT: zero official grades, progress awards, quizzes, rubrics, or revision cards
        self.assertEqual(Attempt.objects.count(), 0)
        self.assertEqual(PracticeSetAttempt.objects.count(), 0)
        self.assertEqual(RevisionCardState.objects.count(), 0)
        self.assertEqual(LessonProgress.objects.filter(completed=True).count(), 0)
        self.assertEqual(SimulationAttempt.objects.count(), 0)
        self.assertEqual(RubricSubmission.objects.count(), 0)

    def test_faculty_checklist_review_separate_and_immutable_after_version_edit(self):
        station = self._publish(self._create_draft())
        v1 = station.published_version
        t0 = timezone.now() - timedelta(minutes=5)
        att, _ = start_or_resume_station_attempt(self.s1, station, now=t0)
        att, _ = finish_station_attempt(att, now=t0 + timedelta(minutes=2))
        self.client.force_login(self.s1)
        self.client.post(
            reverse("station_self_assess", args=[att.pk]),
            {"item_item-1": "done", "item_item-2": "done", "self_notes": "Felt confident"},
        )

        # Also start an in-progress run for s2 BEFORE editing to v2
        s2_att, _ = start_or_resume_station_attempt(self.s2, station, now=t0 + timedelta(minutes=1))

        # Faculty submits separate checklist review for s1's run
        self.client.force_login(self.fac)
        rev_url = reverse("faculty_station_review", args=[self.lesson.pk, station.pk, att.pk])
        # Cannot review s2's in-progress run yet
        s2_rev_url = reverse("faculty_station_review", args=[self.lesson.pk, station.pk, s2_att.pk])
        self.assertRedirects(
            self.client.get(s2_rev_url),
            reverse("faculty_station_edit", args=[self.lesson.pk, station.pk]),
        )

        self.client.post(
            rev_url,
            {
                "status_item-1": "met",
                "comment_item-1": "Accurate naming",
                "status_item-2": "needs_work",
                "comment_item-2": "Reversed items 2 and 3",
                "feedback": "Good naming; double-check sequence.",
            },
        )
        # Second final submission cannot overwrite completed review
        self.client.post(
            rev_url,
            {
                "status_item-1": "not_observed",
                "status_item-2": "not_observed",
                "feedback": "OVERWRITE_ATTEMPT",
            },
        )
        review = StationFacultyReview.objects.get(attempt=att)
        self.assertEqual(review.feedback, "Good naming; double-check sequence.")
        self.assertEqual(review.station_version_id, v1.pk)

        # Learner self-assessment stays completely intact and distinct!
        att.refresh_from_db()
        self.assertEqual(att.completed_count, 2)
        self.assertEqual(att.self_notes, "Felt confident")

        # Edit station -> creates v2 and publishes; delete source Question image
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])
        station.refresh_from_db()
        self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": make_station_edit_token(station, v1),
                "title": "Updated v2 Station Title",
                "checklist_text": "1 | Brand new v2 criterion",
                "debrief": "VERSION_2_DEBRIEF_NEW",
                "diagram_question": "",
                "keep_existing_diagram": "on",
                "action": "save_publish",
            },
        )
        self.diagram_q.delete()
        station.refresh_from_db()
        self.assertEqual(station.versions.count(), 2)
        self.assertNotEqual(station.published_version_id, v1.pk)

        # s1's historical result STILL shows v1 debrief, v1 checklist, immutable copied diagram & both sources
        self.client.force_login(self.s1)
        res = self.client.get(reverse("station_result", args=[att.pk]))
        self.assertContains(res, "VERSION_1_DEBRIEF_SECRET")
        self.assertNotContains(res, "VERSION_2_DEBRIEF_NEW")
        self.assertNotContains(res, "Brand new v2 criterion")
        self.assertContains(res, "Good naming; double-check sequence.")
        self.assertContains(res, "Your self-assessment")
        self.assertContains(res, "Separate faculty checklist review")
        # Copied diagram still serves cleanly even after source question deletion!
        img_resp = self.client.get(reverse("station_version_image", args=[v1.pk]))
        self.assertEqual(img_resp.status_code, 200)
        self.assertTrue(b"".join(img_resp.streaming_content).startswith(b"\x89PNG"))
        if getattr(img_resp, "file_to_stream", None):
            img_resp.file_to_stream.close()

        # s2's in-progress run stays pinned to v1 even after closing station
        self.client.force_login(self.fac)
        v2 = station.published_version
        self.client.post(
            edit_url,
            {"version_token": make_station_edit_token(station, v2), "action": "close"},
        )
        self.client.force_login(self.s2)
        s2_page = self.client.get(reverse("station_attempt", args=[s2_att.pk]))
        self.assertContains(s2_page, "Fictional Shape Sequence")
        self.assertNotContains(s2_page, "Updated v2 Station Title")
        # Closed station blocks NEW runs
        s2_att, _ = finish_station_attempt(s2_att, now=t0 + timedelta(minutes=3))
        new_try, created = start_or_resume_station_attempt(self.s2, station)
        self.assertIsNone(new_try)
        self.assertFalse(created)

    def test_permissions_privacy_no_self_review_and_offline_isolation(self):
        station = self._publish(self._create_draft())
        att, _ = start_or_resume_station_attempt(self.s1, station)
        att, _ = finish_station_attempt(att)
        self.client.force_login(self.s1)
        self.client.post(
            reverse("station_self_assess", args=[att.pk]),
            {"item_item-1": "done", "item_item-2": "missed", "self_notes": "PRIVATE_S1_NOTE"},
        )
        res_url = reverse("station_result", args=[att.pk])
        rev_url = reverse("faculty_station_review", args=[self.lesson.pk, station.pk, att.pk])
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])

        # Offline lesson content NEVER includes student responses or debrief
        offline_html = self.client.get(reverse("lesson_offline_content", args=[self.lesson.pk]))
        self.assertNotContains(offline_html, "PRIVATE_S1_NOTE")
        self.assertNotContains(offline_html, "VERSION_1_DEBRIEF_SECRET")

        # Another enrolled learner (s2) cannot read s1's attempt, image, or review URLs
        self.client.force_login(self.s2)
        for path in (res_url, rev_url, edit_url):
            self.assertEqual(self.client.get(path).status_code, 404)

        # Outsider cannot read lesson stations or attempt
        self.client.force_login(self.outsider)
        self.assertEqual(self.client.get(self.student_list_url).status_code, 404)
        self.assertEqual(self.client.get(res_url).status_code, 404)

        # Unrelated instructor cannot access authoring or review
        self.client.force_login(self.other_fac)
        for path in (self.fac_list_url, edit_url, rev_url):
            self.assertFalse(user_can_access_next(self.other_fac, path))
            self.assertEqual(self.client.get(path).status_code, 404)

        # Revoked teacher denied
        self.fac.groups.clear()
        self.client.force_login(self.fac)
        self.assertEqual(self.client.get(edit_url).status_code, 404)
        self.assertEqual(self.client.get(rev_url).status_code, 404)

        # No self-review even after reassigning course instructor to student
        self.s1.is_staff = True
        self.s1.save()
        self.s1.groups.add(ensure_faculty_group())
        self.course.instructor = self.s1
        self.course.save()
        self.client.force_login(self.s1)
        self.assertEqual(self.client.get(rev_url).status_code, 404)
        with self.assertRaises(IntegrityError), transaction.atomic():
            StationFacultyReview.objects.create(
                attempt=att,
                student=self.s1,
                reviewer=self.s1,
                station_version=att.version,
                checklist_results=[],
                feedback="Self",
            )

        # Revoking student enrolment hides historical result
        self.course.instructor = self.fac
        self.course.save()
        self.course.students.remove(self.s1)
        self.assertEqual(self.client.get(res_url).status_code, 404)

    def test_database_constraints_active_run_and_duration(self):
        station = self._publish(self._create_draft())
        v1 = station.published_version
        now = timezone.now()
        StationAttempt.objects.create(
            station=station,
            version=v1,
            student=self.s1,
            status=StationAttempt.STATUS_IN_PROGRESS,
            started_at=now,
            deadline_at=now + timedelta(minutes=4),
        )
        with self.assertRaises(IntegrityError), transaction.atomic():
            StationAttempt.objects.create(
                station=station,
                version=v1,
                student=self.s1,
                status=StationAttempt.STATUS_IN_PROGRESS,
                started_at=now,
                deadline_at=now + timedelta(minutes=4),
            )
        with self.assertRaises(IntegrityError), transaction.atomic():
            PracticalStationVersion.objects.create(
                station=station,
                version_number=99,
                title="Bad duration",
                instructions="x",
                duration_minutes=0,
                sections=[],
                checklist_items=[],
                debrief="x",
            )

    def test_draft_edit_conflict_published_conflict_stale_publish_close_and_unknown_action(self):
        station = self._create_draft()
        v1 = station.versions.get()
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])
        self.client.force_login(self.fac)
        tok1 = make_station_edit_token(station, v1)

        # Two tabs on an unused draft: Tab A saves in place (rev 1 -> 2), Tab B rejected (409)
        r_a = self.client.post(
            edit_url,
            {**self.valid_payload, "version_token": tok1, "title": "A-new", "action": "save"},
        )
        self.assertEqual(r_a.status_code, 302)
        station.refresh_from_db()
        v1.refresh_from_db()
        self.assertEqual(v1.title, "A-new")
        self.assertEqual(station.edit_revision, 2)

        r_b = self.client.post(
            edit_url,
            {**self.valid_payload, "version_token": tok1, "title": "B-stale", "action": "save"},
        )
        self.assertEqual(r_b.status_code, 409)
        self.assertContains(r_b, "B-stale", status_code=409)
        self.assertContains(r_b, "A-new", status_code=409)
        self.assertContains(r_b, "Reload latest version", status_code=409)
        v1.refresh_from_db()
        self.assertEqual(v1.title, "A-new")

        # Stale publish using tok1 rejected (cannot publish unreviewed draft)
        r_sp = self.client.post(edit_url, {"version_token": tok1, "action": "publish"})
        self.assertEqual(r_sp.status_code, 409)
        station.refresh_from_db()
        self.assertEqual(station.status, PracticalStation.STATUS_DRAFT)

        # Missing or bare-PK edit token rejected for save, publish, close
        for bad_tok in ("", str(v1.pk), "abc:1", "1:0"):
            for act in ("save", "save_publish", "publish", "close"):
                with self.subTest(bad_tok=bad_tok, act=act):
                    resp = self.client.post(
                        edit_url,
                        {**self.valid_payload, "version_token": bad_tok, "action": act},
                    )
                    self.assertEqual(resp.status_code, 409)

        # Unknown and empty action rejected with 400
        tok2 = make_station_edit_token(station, v1)
        for bad_act in ("", "delete_all", "mystery"):
            resp = self.client.post(
                edit_url, {**self.valid_payload, "version_token": tok2, "action": bad_act}
            )
            self.assertEqual(resp.status_code, 400)

        # Valid publish succeeds once; duplicate publish rejected with 409
        r_pub1 = self.client.post(edit_url, {"version_token": tok2, "action": "publish"})
        self.assertEqual(r_pub1.status_code, 302)
        r_pub2 = self.client.post(edit_url, {"version_token": tok2, "action": "publish"})
        self.assertEqual(r_pub2.status_code, 409)

        # Published station: two editors race on v1 -> v2; unpublished draft clearly shown
        station.refresh_from_db()
        tok_pub = make_station_edit_token(station, v1)
        r_ed1 = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": tok_pub,
                "title": "Draft v2 title",
                "action": "save",
            },
        )
        self.assertEqual(r_ed1.status_code, 302)
        r_ed2 = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": tok_pub,
                "title": "Stale v2 overwrite",
                "action": "save",
            },
        )
        self.assertEqual(r_ed2.status_code, 409)
        station.refresh_from_db()
        latest_v2 = station.versions.order_by("-version_number").first()
        self.assertEqual(latest_v2.title, "Draft v2 title")
        self.assertEqual(station.published_version_id, v1.pk)

        # Faculty list & edit pages distinguish Live v1 from Unpublished Draft v2
        list_resp = self.client.get(self.fac_list_url)
        self.assertContains(list_resp, "Live: v1")
        self.assertContains(list_resp, "Draft: v2")
        edit_resp = self.client.get(edit_url)
        self.assertContains(edit_resp, "Publish v2 to course")
        self.assertContains(edit_resp, "Unpublished draft v2 saved")

        # Stale close rejected; current close succeeds once, duplicate close rejected
        r_close_stale = self.client.post(edit_url, {"version_token": tok_pub, "action": "close"})
        self.assertEqual(r_close_stale.status_code, 409)
        tok_v2 = make_station_edit_token(station, latest_v2)
        r_close1 = self.client.post(edit_url, {"version_token": tok_v2, "action": "close"})
        self.assertEqual(r_close1.status_code, 302)
        r_close2 = self.client.post(edit_url, {"version_token": tok_v2, "action": "close"})
        self.assertEqual(r_close2.status_code, 409)

    def test_diagram_failures_atomic_no_orphans_no_path_leak_and_recovery(self):
        self.client.force_login(self.fac)

        # 1. Missing source file on create -> 200, field error, input preserved, 0 orphan stations, no path leaked
        orig_name = self.diagram_q.image.name
        self.diagram_q.image.name = "missing/synthetic-unavailable-s04.png"
        self.diagram_q.save(update_fields=["image"])
        resp = self.client.post(
            self.fac_list_url, {**self.valid_payload, "title": "Recoverable Missing Img"}
        )
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Recoverable Missing Img")
        self.assertContains(resp, "unavailable or unreadable")
        self.assertNotContains(resp, "/tmp/")
        self.assertNotContains(resp, "missing/synthetic-unavailable-s04.png")
        self.assertEqual(PracticalStation.objects.count(), 0)
        self.assertEqual(PracticalStation.objects.filter(versions__isnull=True).count(), 0)

        # 2. Invalid image bytes on create -> 200, field error, 0 orphan stations
        self.diagram_q.image.save("corrupt.png", ContentFile(b"NOT_A_REAL_PNG_FILE"), save=True)
        resp_bad = self.client.post(
            self.fac_list_url, {**self.valid_payload, "title": "Corrupt Img Attempt"}
        )
        self.assertEqual(resp_bad.status_code, 200)
        self.assertContains(resp_bad, "Corrupt Img Attempt")
        self.assertContains(resp_bad, "not a valid supported")
        self.assertEqual(PracticalStation.objects.count(), 0)

        # 3. Restore valid image, simulate storage save OSError -> 200, 0 orphan stations
        self.diagram_q.image.save("shapes_restored.png", ContentFile(_make_png()), save=True)
        storage = self.diagram_q.image.storage
        with patch.object(storage, "save", side_effect=OSError("/secret/disk/full")):
            resp_io = self.client.post(
                self.fac_list_url, {**self.valid_payload, "title": "Storage Failure Attempt"}
            )
        self.assertEqual(resp_io.status_code, 200)
        self.assertContains(resp_io, "Storage Failure Attempt")
        self.assertContains(resp_io, "could not be saved")
        self.assertNotContains(resp_io, "/secret/disk/full")
        self.assertEqual(PracticalStation.objects.count(), 0)

        # 4. DB failure after diagram write cleans up ONLY the newly written file
        saved_names = []
        real_save = storage.save

        def track_save(name, content, max_length=None):
            out = real_save(name, content, max_length=max_length)
            saved_names.append(out)
            return out

        with patch.object(storage, "save", side_effect=track_save), patch.object(
            PracticalStationVersion, "save", side_effect=IntegrityError("boom")
        ):
            with self.assertRaises(IntegrityError):
                self.client.post(self.fac_list_url, self.valid_payload)
        self.assertEqual(PracticalStation.objects.count(), 0)
        self.assertEqual(len(saved_names), 1)
        self.assertFalse(storage.exists(saved_names[0]))
        self.assertTrue(storage.exists(self.diagram_q.image.name))

        # 5. Recovery: create valid station with diagram, publish, then fail edit keeping missing previous diagram
        station = self._publish(self._create_draft())
        v1 = station.published_version
        orig_v1_img = v1.diagram_image.name
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])
        v1.diagram_image.name = "missing/gone-v1.png"
        v1.save(update_fields=["diagram_image"])
        station.refresh_from_db()
        r_miss_prev = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": make_station_edit_token(station, v1),
                "diagram_question": "",
                "keep_existing_diagram": "on",
                "title": "Edit With Missing Prev",
                "action": "save",
            },
        )
        self.assertEqual(r_miss_prev.status_code, 200)
        self.assertContains(r_miss_prev, "previous version")
        self.assertNotContains(r_miss_prev, "missing/gone-v1.png")
        self.assertEqual(station.versions.count(), 1)
        self.assertTrue(storage.exists(orig_v1_img))

        # Restore v1 image; verify instructor can intentionally switch to text-only v2 while v1 keeps diagram
        v1.diagram_image.name = orig_v1_img
        v1.save(update_fields=["diagram_image"])
        station.refresh_from_db()
        r_text_only = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": make_station_edit_token(station, v1),
                "diagram_question": "",
                "diagram_alt": "",
                "keep_existing_diagram": "",
                "title": "Text-only v2",
                "action": "save_publish",
            },
        )
        self.assertEqual(r_text_only.status_code, 302)
        v1.refresh_from_db()
        self.assertTrue(bool(v1.diagram_image))
        station.refresh_from_db()
        self.assertFalse(bool(station.published_version.diagram_image))

        # Clean up restored filename reference for sibling tests
        self.diagram_q.image.name = orig_name
        self.diagram_q.save(update_fields=["image"])

    def test_resume_card_displays_pinned_version_and_timer_anchors_server_time(self):
        station = self._publish(self._create_draft())
        v1 = station.published_version
        t0 = timezone.now() - timedelta(minutes=1)
        run_s1, _ = start_or_resume_station_attempt(self.s1, station, now=t0)
        orig_deadline = run_s1.deadline_at

        # Publish v2 (8 min, different title)
        self.client.force_login(self.fac)
        station.refresh_from_db()
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])
        resp = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": make_station_edit_token(station, v1),
                "title": "Updated v2 Eight Min",
                "duration_minutes": 8,
                "action": "save_publish",
            },
        )
        self.assertEqual(resp.status_code, 302)
        station.refresh_from_db()
        v2 = station.published_version
        self.assertEqual(v2.duration_minutes, 8)

        # s1 sees pinned v1 (4 min, original title) + newer v2 hint on resume card
        self.client.force_login(self.s1)
        list_resp = self.client.get(self.student_list_url)
        card = list_resp.context["station_cards"][0]
        self.assertEqual(card["version"], run_s1.version)
        self.assertEqual(card["published_version"], v2)
        self.assertTrue(card["has_newer_version"])
        self.assertContains(list_resp, "Resume active run (v1)")
        self.assertContains(list_resp, "4 min")
        self.assertContains(list_resp, "Newer version available after you finish")

        # Opening/refreshing active attempt never resets deadline and exposes server_now_ms
        att_resp = self.client.get(reverse("station_attempt", args=[run_s1.pk]))
        self.assertIn("server_now_ms", att_resp.context)
        self.assertContains(att_resp, "data-server-now-ms=")
        run_s1.refresh_from_db()
        self.assertEqual(run_s1.deadline_at, orig_deadline)

        # Meanwhile s2 starts v2 (8 min) cleanly
        self.client.force_login(self.s2)
        s2_list = self.client.get(self.student_list_url)
        s2_card = s2_list.context["station_cards"][0]
        self.assertEqual(s2_card["version"], v2)
        run_s2, created_s2 = start_or_resume_station_attempt(self.s2, station)
        self.assertTrue(created_s2)
        self.assertEqual(run_s2.version, v2)

        # Closing station keeps s1's active run visible with pinned version & remaining time
        self.client.force_login(self.fac)
        self.client.post(
            edit_url,
            {"version_token": make_station_edit_token(station, v2), "action": "close"},
        )
        self.client.force_login(self.s1)
        closed_resp = self.client.get(self.student_list_url)
        self.assertEqual(len(closed_resp.context["closed_active"]), 1)
        self.assertEqual(closed_resp.context["closed_active"][0]["version"], v1)
        self.assertContains(closed_resp, "Resume run (v1)")

    def test_student_history_and_faculty_versions_pagination_and_query_bounds(self):
        station = self._publish(self._create_draft())
        # Empty state
        self.client.force_login(self.s1)
        empty = self.client.get(self.student_list_url)
        self.assertContains(empty, "Completed practice runs will appear here")
        self.assertEqual(empty.context["page_obj"].paginator.count, 0)

        # Create 31 runs with tied timestamps to verify deterministic pagination & zero duplicates
        tied_ts = timezone.now() - timedelta(hours=2)
        runs = []
        for i in range(31):
            run, _ = start_or_resume_station_attempt(self.s1, station, now=tied_ts)
            if i == 0:
                # Oldest run gets self-assessment + faculty review
                run, _ = finish_station_attempt(run, now=tied_ts + timedelta(minutes=1))
                self.client.post(
                    reverse("station_self_assess", args=[run.pk]),
                    {"item_item-1": "done", "item_item-2": "done"},
                )
                StationFacultyReview.objects.create(
                    attempt=run,
                    student=self.s1,
                    reviewer=self.fac,
                    station_version=run.version,
                    checklist_results=[],
                    feedback="OLDEST_FEEDBACK_ON_PAGE_3",
                )
            elif i == 1:
                # Leave one unfinished self-assessment to confirm it stays surfaced
                run, _ = finish_station_attempt(run, now=tied_ts + timedelta(minutes=1))
            else:
                run, _ = finish_station_attempt(run, now=tied_ts + timedelta(minutes=1))
                StationAttempt.objects.filter(pk=run.pk).update(
                    status=StationAttempt.STATUS_SELF_ASSESSED,
                    self_assessed_at=tied_ts + timedelta(minutes=2),
                )
            runs.append(run)

        seen_pks = []
        for pg, expected_len in ((1, 15), (2, 15), (3, 1)):
            r = self.client.get(f"{self.student_list_url}?page={pg}")
            self.assertEqual(r.status_code, 200)
            items = list(r.context["page_obj"])
            self.assertEqual(len(items), expected_len)
            seen_pks.extend(a.pk for a in items)
            if pg == 1:
                # Unfinished self-assessment is surfaced prominently
                self.assertEqual(r.context["unfinished_sa_count"], 1)
                self.assertContains(r, "Unfinished self-assessments (1)")
        self.assertEqual(len(seen_pks), 31)
        self.assertEqual(len(set(seen_pks)), 31)

        # Oldest run on page 3 with faculty review is still reachable
        oldest = runs[0]
        res_old = self.client.get(reverse("station_result", args=[oldest.pk]))
        self.assertContains(res_old, "OLDEST_FEEDBACK_ON_PAGE_3")

        # Bounded query count check (constant regardless of history size)
        with self.assertNumQueries(11):
            # session, user, lesson+enrolment, published, active,
            # unfinished count, unfinished items, history count, history page,
            # role_context (faculty_application, userprofile)
            self.client.get(f"{self.student_list_url}?page=1")

        # Unrelated student sees 0 runs; revoked enrolment gets 404
        self.client.force_login(self.s2)
        self.assertEqual(self.client.get(self.student_list_url).context["page_obj"].paginator.count, 0)
        self.course.students.remove(self.s1)
        self.client.force_login(self.s1)
        self.assertEqual(self.client.get(self.student_list_url).status_code, 404)

        # Instructor version history pagination (12 versions -> 2 pages) preserves learner-run page param
        self.client.force_login(self.fac)
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, station.pk])
        for n in range(2, 13):
            station.refresh_from_db()
            latest = station.versions.order_by("-version_number").first()
            r_ver = self.client.post(
                edit_url,
                {
                    **self.valid_payload,
                    "version_token": make_station_edit_token(station, latest),
                    "title": f"Station v{n}",
                    "action": "save",
                },
            )
            self.assertEqual(r_ver.status_code, 302)
        p_ver2 = self.client.get(f"{edit_url}?page=2&ver_page=2")
        self.assertEqual(p_ver2.status_code, 200)
        self.assertEqual(p_ver2.context["versions_page"].number, 2)
        self.assertEqual(len(p_ver2.context["versions_page"]), 2)
        self.assertEqual(p_ver2.context["attempts_page"].number, 2)
        self.assertContains(p_ver2, "page=2&amp;ver_page=1")
        self.assertContains(p_ver2, "page=1&amp;ver_page=2")

    def test_unavailable_draft_image_blocks_publish_reopen_and_save_publish(self):
        self.client.force_login(self.fac)

        # 1. Draft with missing stored diagram cannot be published via 'publish'
        draft = self._create_draft()
        v1 = draft.versions.get()
        orig_name = v1.diagram_image.name
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, draft.pk])
        v1.diagram_image.name = "missing/synthetic-draft-gone.png"
        v1.save(update_fields=["diagram_image"])
        rev_before = draft.edit_revision

        tok = make_station_edit_token(draft, v1)
        r_pub = self.client.post(edit_url, {"action": "publish", "version_token": tok})
        self.assertEqual(r_pub.status_code, 200)
        self.assertContains(r_pub, "unavailable or unreadable")
        self.assertContains(r_pub, "Keep current diagram")
        self.assertNotContains(r_pub, "missing/synthetic-draft-gone.png")
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_DRAFT)
        self.assertIsNone(draft.published_version_id)
        self.assertEqual(draft.edit_revision, rev_before)

        # 2. Same draft cannot be published via 'save_publish' keeping the missing diagram
        r_sp = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": tok,
                "diagram_question": "",
                "keep_existing_diagram": "on",
                "title": "Blocked Save Publish",
                "action": "save_publish",
            },
        )
        self.assertEqual(r_sp.status_code, 200)
        self.assertContains(r_sp, "unavailable or unreadable")
        self.assertContains(r_sp, "Blocked Save Publish")
        draft.refresh_from_db()
        v1.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_DRAFT)
        self.assertEqual(draft.edit_revision, rev_before)
        self.assertNotEqual(v1.title, "Blocked Save Publish")

        # 3. Corrupt stored image bytes also block publish and save_publish
        v1.diagram_image.save("corrupt_draft.png", ContentFile(b"BAD_BYTES"), save=True)
        r_bad_pub = self.client.post(edit_url, {"action": "publish", "version_token": tok})
        self.assertEqual(r_bad_pub.status_code, 200)
        self.assertContains(r_bad_pub, "not a valid supported")
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_DRAFT)
        self.assertEqual(draft.edit_revision, rev_before)

        # 4. Empty diagram_alt blocks publish
        v1.diagram_image.name = orig_name
        v1.diagram_alt = "   "
        v1.save(update_fields=["diagram_image", "diagram_alt"])
        r_alt = self.client.post(edit_url, {"action": "publish", "version_token": tok})
        self.assertEqual(r_alt.status_code, 200)
        self.assertContains(r_alt, "accessible description")
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_DRAFT)

        # 5. Copied diagram stays valid & publishes even after source question is deleted!
        v1.diagram_alt = "Valid copied synthetic diagram"
        v1.save(update_fields=["diagram_alt"])
        self.diagram_q.delete()
        r_ok = self.client.post(edit_url, {"action": "publish", "version_token": tok})
        self.assertEqual(r_ok.status_code, 302)
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_PUBLISHED)
        self.assertEqual(draft.published_version_id, v1.pk)

        # 6. Closing then making stored diagram missing blocks reopening via 'publish'
        tok2 = make_station_edit_token(draft, v1)
        self.client.post(edit_url, {"action": "close", "version_token": tok2})
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_CLOSED)
        v1.diagram_image.name = "missing/reopen-gone.png"
        v1.save(update_fields=["diagram_image"])
        rev_closed = draft.edit_revision
        tok3 = make_station_edit_token(draft, v1)
        r_reopen = self.client.post(edit_url, {"action": "publish", "version_token": tok3})
        self.assertEqual(r_reopen.status_code, 200)
        self.assertContains(r_reopen, "unavailable or unreadable")
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_CLOSED)
        self.assertEqual(draft.edit_revision, rev_closed)

        # 7. Recovery: uncheck keep_existing_diagram to deliberately switch to text-only and publish
        r_recover = self.client.post(
            edit_url,
            {
                **self.valid_payload,
                "version_token": tok3,
                "diagram_question": "",
                "diagram_alt": "",
                "keep_existing_diagram": "",
                "title": "Recovered Text Only",
                "action": "save_publish",
            },
        )
        self.assertEqual(r_recover.status_code, 302)
        draft.refresh_from_db()
        self.assertEqual(draft.status, PracticalStation.STATUS_PUBLISHED)
        self.assertEqual(draft.published_version.title, "Recovered Text Only")
        self.assertFalse(bool(draft.published_version.diagram_image))

        # 8. Preview warns safely without exposing paths when diagram is missing
        v_live = draft.published_version
        v_live.diagram_image.name = "missing/preview-gone.png"
        v_live.diagram_alt = "Preview missing"
        v_live.save(update_fields=["diagram_image", "diagram_alt"])
        prev = self.client.get(reverse("faculty_station_preview", args=[self.lesson.pk, draft.pk]))
        self.assertEqual(prev.status_code, 200)
        self.assertContains(prev, "unavailable or unreadable")
        self.assertNotContains(prev, "missing/preview-gone.png")

    def test_dashboard_station_integration_access_and_query_bounds(self):
        # Initially hidden when student has no relevant station activity
        self.client.force_login(self.s1)
        empty_dash = self.client.get(reverse("student_dashboard"))
        self.assertEqual(empty_dash.context["station_summary"]["total"], 0)
        self.assertNotContains(empty_dash, 'id="practical-stations-heading"')

        # Create second course and station to test course filters & priority ordering
        other_course = Course.objects.create(title="Second Course", instructor=self.fac)
        other_course.students.add(self.s1)
        other_lesson = Lesson.objects.create(
            course=other_course, title="Second Lesson", body="Synthetic.", published=True
        )
        st1 = self._publish(self._create_draft())
        st2 = self._publish(self._create_draft({"title": "Closed Active Station"}))
        st3_ver_payload = {
            **self.valid_payload,
            "title": "Second Course Station",
            "diagram_question": "",
            "diagram_alt": "",
        }
        self.client.force_login(self.fac)
        self.client.post(reverse("faculty_lesson_stations", args=[other_lesson.pk]), st3_ver_payload)
        st3 = PracticalStation.objects.get(lesson=other_lesson)
        st3_v1 = st3.versions.get()
        self.client.post(
            reverse("faculty_station_edit", args=[other_lesson.pk, st3.pk]),
            {"action": "publish", "version_token": make_station_edit_token(st3, st3_v1)},
        )
        st3.refresh_from_db()

        # s1 has: (a) active run on closed st2, (b) finished awaiting checklist on st1,
        # (c) self-assessed + faculty reviewed run on st3, (d) self-assessed WITHOUT review (excluded from student dash)
        run_closed_active, _ = start_or_resume_station_attempt(self.s1, st2)
        self.client.post(
            reverse("faculty_station_edit", args=[self.lesson.pk, st2.pk]),
            {"action": "close", "version_token": make_station_edit_token(st2, st2.published_version)},
        )
        run_checklist, _ = start_or_resume_station_attempt(self.s1, st1)
        run_checklist, _ = finish_station_attempt(run_checklist)

        run_reviewed, _ = start_or_resume_station_attempt(self.s1, st3)
        run_reviewed, _ = finish_station_attempt(run_reviewed)
        self.client.force_login(self.s1)
        self.client.post(
            reverse("station_self_assess", args=[run_reviewed.pk]),
            {"item_item-1": "done", "item_item-2": "done", "self_notes": "PRIVATE_NOTE_NEVER_ON_DASH"},
        )
        StationFacultyReview.objects.create(
            attempt=run_reviewed,
            student=self.s1,
            reviewer=self.fac,
            station_version=run_reviewed.version,
            checklist_results=[],
            feedback="PRIVATE_FEEDBACK_ONLY_ON_RESULT_PAGE",
        )

        # Student dashboard prioritizes active -> checklist -> feedback, leaks no private data
        dash = self.client.get(reverse("student_dashboard"))
        summary = dash.context["station_summary"]
        self.assertEqual(summary["total"], 3)
        self.assertEqual([r["kind"] for r in summary["items"]], ["active", "checklist", "feedback"])
        self.assertTrue(summary["items"][0]["station_closed"])
        self.assertContains(dash, "Closed Active Station")
        self.assertContains(dash, "Resume")
        self.assertContains(dash, "Complete checklist")
        self.assertContains(dash, "View feedback")
        self.assertNotContains(dash, "PRIVATE_NOTE_NEVER_ON_DASH")
        self.assertNotContains(dash, "PRIVATE_FEEDBACK_ONLY_ON_RESULT_PAGE")
        self.assertNotContains(dash, "VERSION_1_DEBRIEF_SECRET")
        self.assertNotContains(dash, "unread")

        # Direct links work & student full list filters cleanly
        full_url = reverse("student_stations_list")
        self.assertEqual(self.client.get(full_url + "?filter=active").context["page_obj"].paginator.count, 1)
        self.assertEqual(self.client.get(full_url + "?filter=checklist").context["page_obj"].paginator.count, 1)
        self.assertEqual(self.client.get(full_url + "?filter=feedback").context["page_obj"].paginator.count, 1)
        self.assertEqual(self.client.get(full_url + "?filter=bogus").context["active_filter"], "all")

        # Second student sees nothing
        self.client.force_login(self.s2)
        self.assertEqual(self.client.get(reverse("student_dashboard")).context["station_summary"]["total"], 0)
        self.assertEqual(self.client.get(reverse("station_attempt", args=[run_closed_active.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("station_result", args=[run_reviewed.pk])).status_code, 404)

        # Student revoking enrolment hides from dashboard & blocks direct link
        self.course.students.remove(self.s1)
        self.client.force_login(self.s1)
        s1_after_revoke = self.client.get(reverse("student_dashboard"))
        self.assertEqual(s1_after_revoke.context["station_summary"]["total"], 1)  # only other_course remains
        self.assertEqual(self.client.get(reverse("station_attempt", args=[run_closed_active.pk])).status_code, 404)

        # Faculty pending reviews queue: run_checklist IS pending; run_closed_active (in progress) & run_reviewed (reviewed) are NOT
        # Note: historical enrolment preserved — run_checklist stays reviewable even after s1 unenrolled!
        self.client.force_login(self.fac)
        fdash = self.client.get(reverse("faculty_dashboard"))
        self.assertEqual(fdash.context["pending_station_review_count"], 1)
        self.assertContains(fdash, "Finished (awaiting self-assessment)")
        self.assertContains(fdash, "Review checklist")
        self.assertNotContains(fdash, "PRIVATE_NOTE_NEVER_ON_DASH")

        # Course filter works
        fqueue_url = reverse("faculty_station_reviews_queue")
        self.assertEqual(self.client.get(fqueue_url, {"course": self.course.pk}).context["pending_count"], 1)
        self.assertEqual(self.client.get(fqueue_url, {"course": other_course.pk}).context["pending_count"], 0)

        # Non-faculty blocked from pending review queue
        self.client.force_login(self.s1)
        self.assertEqual(self.client.get(fqueue_url).status_code, 404)

        # Other faculty sees 0 rows in pending queue
        self.client.force_login(self.other_fac)
        self.assertEqual(self.client.get(fqueue_url).context["pending_count"], 0)

        # Submitting review removes row from pending queue and adds feedback to eligible student
        self.course.students.add(self.s1)
        self.client.force_login(self.fac)
        rev_url = reverse(
            "faculty_station_review",
            args=[self.lesson.pk, st1.pk, run_checklist.pk],
        )
        self.client.post(
            rev_url,
            {
                "status_item-1": "met",
                "comment_item-1": "",
                "status_item-2": "needs_work",
                "comment_item-2": "Check step 2",
                "feedback": "Helpful formative note",
            },
        )
        self.assertEqual(self.client.get(fqueue_url).context["pending_count"], 0)
        self.assertEqual(self.client.get(reverse("faculty_dashboard")).context["pending_station_review_count"], 0)

        # Verify bounded query count: compare small non-zero cohort (2 rows) vs large (22 rows)
        def _count_queries(client, url):
            from django.db import connection
            from django.test.utils import CaptureQueriesContext
            with CaptureQueriesContext(connection) as ctx:
                client.get(url)
            return len(ctx)

        # Seed 2 pending reviews for faculty (s2) and 2 feedback items for student (s1)
        self.course.students.add(self.s2)
        for _ in range(2):
            r, _ = start_or_resume_station_attempt(self.s2, st1)
            r, _ = finish_station_attempt(r)
        self.client.force_login(self.fac)
        small_fac_q = _count_queries(self.client, reverse("faculty_dashboard"))
        self.client.force_login(self.s1)
        small_stu_q = _count_queries(self.client, reverse("student_dashboard"))

        for _ in range(20):
            r, _ = start_or_resume_station_attempt(self.s2, st1)
            r, _ = finish_station_attempt(r)
        self.client.force_login(self.fac)
        large_fac_q = _count_queries(self.client, reverse("faculty_dashboard"))
        self.assertEqual(large_fac_q, small_fac_q)

        # Add more student feedback rows and verify student_dashboard queries remain constant
        for _ in range(10):
            r, _ = start_or_resume_station_attempt(self.s1, st1)
            r, _ = finish_station_attempt(r)
            StationAttempt.objects.filter(pk=r.pk).update(
                status=StationAttempt.STATUS_SELF_ASSESSED,
                self_assessed_at=timezone.now(),
            )
            StationFacultyReview.objects.create(
                attempt=r, student=self.s1, reviewer=self.fac,
                station_version=r.version, checklist_results=[], feedback="Note",
            )
        self.client.force_login(self.s1)
        large_stu_q = _count_queries(self.client, reverse("student_dashboard"))
        self.assertEqual(large_stu_q, small_stu_q)
        self.assertEqual(self.client.get(reverse("student_stations_list")).context["page_obj"].paginator.num_pages, 1)

        # Formative isolation: zero quiz Attempt / LessonProgress / RevisionCardState altered
        from .models import Attempt, LessonProgress, RevisionCardState
        self.assertEqual(Attempt.objects.count(), 0)
        self.assertEqual(LessonProgress.objects.count(), 0)
        self.assertEqual(RevisionCardState.objects.count(), 0)

    def test_station_login_redirects_and_post_only_protection(self):
        pw = "local-synthetic-test-only"
        for u in (self.s1, self.fac, self.other_fac):
            u.set_password(pw)
            u.save(update_fields=["password"])

        st = self._publish(self._create_draft())
        self.client.logout()
        att, _ = start_or_resume_station_attempt(self.s1, st)
        att, _ = finish_station_attempt(att)
        initial_attempt_count = StationAttempt.objects.count()

        queue_url = reverse("faculty_station_reviews_queue")
        queue_filtered = f"{queue_url}?course={self.course.pk}"
        login_url = reverse("login")
        edit_url = reverse("faculty_station_edit", args=[self.lesson.pk, st.pk])
        preview_url = reverse("faculty_station_preview", args=[self.lesson.pk, st.pk])
        review_url = reverse(
            "faculty_station_review", args=[self.lesson.pk, st.pk, att.pk]
        )
        start_url = reverse("station_start", args=[st.pk])
        finish_url = reverse("station_finish", args=[att.pk])
        student_list_url = reverse("student_stations_list")

        # 1. Signed-out access to queue redirects to login carrying ?next=...
        anon_resp = self.client.get(queue_filtered)
        self.assertEqual(anon_resp.status_code, 302)
        self.assertIn(login_url, anon_resp["Location"])

        # 2. Student logging in with faculty queue next lands on student_dashboard (200)
        resp = self.client.post(
            login_url,
            {"username": self.s1.username, "password": pw, "next": queue_url},
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.resolver_match.url_name, "student_dashboard")

        resp_filtered = self.client.post(
            login_url,
            {"username": self.s1.username, "password": pw, "next": queue_filtered},
            follow=True,
        )
        self.assertEqual(resp_filtered.status_code, 200)
        self.assertEqual(resp_filtered.resolver_match.url_name, "student_dashboard")

        # Direct queue access remains denied to student
        self.assertEqual(self.client.get(queue_url).status_code, 404)

        # 3. Valid student local destination is preserved
        resp_ok_stu = self.client.post(
            login_url,
            {"username": self.s1.username, "password": pw, "next": student_list_url},
            follow=True,
        )
        self.assertEqual(resp_ok_stu.status_code, 200)
        self.assertEqual(resp_ok_stu.resolver_match.url_name, "student_stations_list")

        # 4. POST-only station actions cannot become GET landing pages after login
        for post_only_url in (start_url, finish_url):
            self.assertFalse(user_can_access_next(self.s1, post_only_url))
            r_post_only = self.client.post(
                login_url,
                {"username": self.s1.username, "password": pw, "next": post_only_url},
                follow=True,
            )
            self.assertEqual(r_post_only.status_code, 200)
            self.assertEqual(r_post_only.resolver_match.url_name, "student_dashboard")
        self.assertEqual(StationAttempt.objects.count(), initial_attempt_count)

        # External redirect protection remains intact
        r_ext = self.client.post(
            login_url,
            {
                "username": self.s1.username,
                "password": pw,
                "next": f"https://evil.example{queue_url}",
            },
            follow=True,
        )
        self.assertEqual(r_ext.status_code, 200)
        self.assertEqual(r_ext.resolver_match.url_name, "student_dashboard")
        self.client.logout()

        # 5. Eligible instructor reaches queue with valid course filter preserved
        r_fac = self.client.post(
            login_url,
            {"username": self.fac.username, "password": pw, "next": queue_filtered},
            follow=True,
        )
        self.assertEqual(r_fac.status_code, 200)
        self.assertEqual(r_fac.resolver_match.url_name, "faculty_station_reviews_queue")
        self.assertEqual(r_fac.context["selected_course_id"], self.course.pk)
        self.assertEqual(r_fac.context["pending_count"], 1)
        self.client.logout()

        # 6. Other instructor cannot land on unassigned station/review routes
        for target in (edit_url, preview_url, review_url):
            self.assertFalse(user_can_access_next(self.other_fac, target))
            r_other = self.client.post(
                login_url,
                {"username": self.other_fac.username, "password": pw, "next": target},
                follow=True,
            )
            self.assertEqual(r_other.status_code, 200)
            self.assertEqual(r_other.resolver_match.url_name, "faculty_dashboard")
            self.client.logout()

        # 7. Mismatched station/attempt IDs cannot pass redirect check
        bad_edit = reverse("faculty_station_edit", args=[self.lesson.pk, 999999])
        bad_review = reverse("faculty_station_review", args=[self.lesson.pk, st.pk, 999999])
        self.assertFalse(user_can_access_next(self.fac, bad_edit))
        self.assertFalse(user_can_access_next(self.fac, bad_review))

        # 8. Revoked faculty falls back to student_dashboard and is denied queue directly
        self.fac.groups.clear()
        self.assertFalse(user_can_access_next(self.fac, queue_url))
        r_revoked = self.client.post(
            login_url,
            {"username": self.fac.username, "password": pw, "next": queue_filtered},
            follow=True,
        )
        self.assertEqual(r_revoked.status_code, 200)
        self.assertEqual(r_revoked.resolver_match.url_name, "student_dashboard")
        self.assertEqual(self.client.get(queue_url).status_code, 404)
        self.client.logout()

        # 9. Self-review route is never a valid login destination even for course instructor
        self.s1.is_staff = True
        self.s1.save(update_fields=["is_staff"])
        self.s1.groups.add(ensure_faculty_group())
        self.course.instructor = self.s1
        self.course.save(update_fields=["instructor"])
        self.assertFalse(user_can_access_next(self.s1, review_url))
        r_self = self.client.post(
            login_url,
            {"username": self.s1.username, "password": pw, "next": review_url},
            follow=True,
        )
        self.assertEqual(r_self.status_code, 200)
        self.assertEqual(r_self.resolver_match.url_name, "faculty_dashboard")

    def test_learner_station_login_redirects_and_access_checks(self):
        pw = "local-synthetic-test-only"
        for u in (self.s1, self.s2, self.fac, self.outsider):
            u.set_password(pw)
            u.save(update_fields=["password"])

        login_url = reverse("login")

        def login_to(user, destination):
            self.client.logout()
            return self.client.post(
                login_url,
                {"username": user.username, "password": pw, "next": destination},
                follow=True,
            )

        st_open = self._publish(self._create_draft({"title": "Open Synthetic Station"}))
        v1 = st_open.published_version
        run_active, _ = start_or_resume_station_attempt(self.s1, st_open)
        run_finished, _ = start_or_resume_station_attempt(self.s1, self._publish(self._create_draft({"title": "Finished Synthetic Station"})))
        run_finished, _ = finish_station_attempt(run_finished)
        run_assessed, _ = start_or_resume_station_attempt(self.s1, self._publish(self._create_draft({"title": "Assessed Synthetic Station"})))
        run_assessed, _ = finish_station_attempt(run_assessed)
        self.client.force_login(self.s1)
        self.client.post(
            reverse("station_self_assess", args=[run_assessed.pk]),
            {"item_item-1": "done", "item_item-2": "missed", "self_notes": "PRIVATE_S1_REFLECTION"},
        )

        # Also create an active run on a station that is later updated & closed (pinned v1)
        st_closed = self._publish(self._create_draft({"title": "Pinned Closed V1"}))
        closed_v1 = st_closed.published_version
        run_closed_active, _ = start_or_resume_station_attempt(self.s1, st_closed)
        self.client.force_login(self.fac)
        edit_closed_url = reverse("faculty_station_edit", args=[self.lesson.pk, st_closed.pk])
        self.client.post(
            edit_closed_url,
            {
                **self.valid_payload,
                "version_token": make_station_edit_token(st_closed, closed_v1),
                "title": "Newer Closed V2",
                "action": "save_publish",
            },
        )
        st_closed.refresh_from_db()
        self.client.post(
            edit_closed_url,
            {
                "version_token": make_station_edit_token(st_closed, st_closed.published_version),
                "action": "close",
            },
        )
        self.client.logout()

        lesson_url = f"{reverse('lesson_stations', args=[self.lesson.pk])}?page=1"
        active_url = reverse("station_attempt", args=[run_active.pk])
        finished_attempt_url = reverse("station_attempt", args=[run_finished.pk])
        finished_sa_url = reverse("station_self_assess", args=[run_finished.pk])
        assessed_sa_url = reverse("station_self_assess", args=[run_assessed.pk])
        result_url = reverse("station_result", args=[run_assessed.pk])
        closed_active_url = reverse("station_attempt", args=[run_closed_active.pk])

        attempt_snapshot = list(
            StationAttempt.objects.order_by("pk").values_list("pk", "status", "version_id")
        )

        # 1. Valid learner destinations preserved (lesson list with query, active run, closed pinned run, result)
        r_lesson = login_to(self.s1, lesson_url)
        self.assertEqual(r_lesson.status_code, 200)
        self.assertEqual(r_lesson.resolver_match.url_name, "lesson_stations")
        self.assertEqual(r_lesson.request["QUERY_STRING"], "page=1")

        r_active = login_to(self.s1, active_url)
        self.assertEqual(r_active.status_code, 200)
        self.assertEqual(r_active.resolver_match.url_name, "station_attempt")

        r_pinned = login_to(self.s1, closed_active_url)
        self.assertEqual(r_pinned.status_code, 200)
        self.assertEqual(r_pinned.resolver_match.url_name, "station_attempt")
        self.assertContains(r_pinned, "Pinned Closed V1")
        self.assertNotContains(r_pinned, "Newer Closed V2")

        r_result = login_to(self.s1, result_url)
        self.assertEqual(r_result.status_code, 200)
        self.assertEqual(r_result.resolver_match.url_name, "station_result")

        # Normal redirects between stages of an owned attempt are preserved
        r_stage1 = login_to(self.s1, finished_attempt_url)
        self.assertEqual(r_stage1.status_code, 200)
        self.assertEqual(r_stage1.resolver_match.url_name, "station_self_assess")

        r_stage2 = login_to(self.s1, assessed_sa_url)
        self.assertEqual(r_stage2.status_code, 200)
        self.assertEqual(r_stage2.resolver_match.url_name, "station_result")

        # 2. Account switch: another enrolled learner cannot land on s1's attempt URLs (no leak, direct 404)
        for target in (active_url, finished_sa_url, result_url):
            self.assertFalse(user_can_access_next(self.s2, target))
            r_switch = login_to(self.s2, target)
            self.assertEqual(r_switch.status_code, 200)
            self.assertEqual(r_switch.resolver_match.url_name, "student_dashboard")
            self.assertNotContains(r_switch, "PRIVATE_S1_REFLECTION")
            self.assertNotContains(r_switch, self.s1.username)
            self.assertEqual(self.client.get(target).status_code, 404)

        # 3. Assigned instructor excluded even if also listed in course.students
        self.course.students.add(self.fac)
        for target in (lesson_url, active_url):
            self.assertFalse(user_can_access_next(self.fac, target))
            r_fac = login_to(self.fac, target)
            self.assertEqual(r_fac.status_code, 200)
            self.assertEqual(r_fac.resolver_match.url_name, "faculty_dashboard")
            self.assertEqual(self.client.get(target).status_code, 404)
        self.course.students.remove(self.fac)

        # 4. Missing records fall back cleanly and remain 404 directly
        missing_lesson_url = reverse("lesson_stations", args=[999999])
        missing_attempt_url = reverse("station_attempt", args=[999999])
        for target in (missing_lesson_url, missing_attempt_url):
            self.assertFalse(user_can_access_next(self.s1, target))
            r_missing = login_to(self.s1, target)
            self.assertEqual(r_missing.status_code, 200)
            self.assertEqual(r_missing.resolver_match.url_name, "student_dashboard")
            self.assertEqual(self.client.get(target).status_code, 404)

        # 5. Unpublished lesson blocks landing and direct access even for enrolled owner
        self.lesson.published = False
        self.lesson.save(update_fields=["published"])
        for target in (lesson_url, active_url, finished_sa_url, result_url):
            self.assertFalse(user_can_access_next(self.s1, target))
            r_unpub = login_to(self.s1, target)
            self.assertEqual(r_unpub.status_code, 200)
            self.assertEqual(r_unpub.resolver_match.url_name, "student_dashboard")
            self.assertEqual(self.client.get(target).status_code, 404)
        self.lesson.published = True
        self.lesson.save(update_fields=["published"])

        # 6. Removed enrolment blocks landing and direct access for former learner
        self.course.students.remove(self.s1)
        for target in (lesson_url, active_url, finished_sa_url, result_url):
            self.assertFalse(user_can_access_next(self.s1, target))
            r_former = login_to(self.s1, target)
            self.assertEqual(r_former.status_code, 200)
            self.assertEqual(r_former.resolver_match.url_name, "student_dashboard")
            self.assertEqual(self.client.get(target).status_code, 404)

        # 7. Non-enrolled outsider blocked
        self.assertFalse(user_can_access_next(self.outsider, lesson_url))
        r_out = login_to(self.outsider, lesson_url)
        self.assertEqual(r_out.status_code, 200)
        self.assertEqual(r_out.resolver_match.url_name, "student_dashboard")
        self.assertEqual(self.client.get(lesson_url).status_code, 404)

        # 8. Login and GET navigation never mutate attempts, progress, or reviews
        self.assertEqual(
            list(StationAttempt.objects.order_by("pk").values_list("pk", "status", "version_id")),
            attempt_snapshot,
        )
        self.assertEqual(Attempt.objects.count(), 0)
        self.assertEqual(LessonProgress.objects.count(), 0)
        self.assertEqual(StationFacultyReview.objects.count(), 0)
