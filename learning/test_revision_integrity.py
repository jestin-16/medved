"""Regression tests for MBBS-047 revision queue integrity & MBBS-035 visual cards."""

import struct
import zlib
from datetime import datetime, timedelta, timezone as dt_timezone
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import (
    Attempt,
    Competency,
    Course,
    CurriculumEdition,
    Lesson,
    PracticeSet,
    ProfessionalPhase,
    Programme,
    Question,
    RevisionCardState,
    Subject,
    Topic,
)
from .services.revision import (
    LEITNER_INTERVALS_DAYS,
    due_revision_cards,
    make_review_token,
    record_attempt_revision_outcomes,
    record_revision_outcome,
    submit_revision_review,
)


def _make_png(color=(0, 118, 106), w=32, h=32):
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


class RevisionIntegrityAndVisualTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.fac = users.create_user("fac-rev", is_staff=True)
        cls.s1 = users.create_user("s1-rev")
        cls.s2 = users.create_user("s2-rev")

        cls.prog = Programme.objects.create(slug="rev-prog", name="Prog", short_name="PR")
        cls.ed = CurriculumEdition.objects.create(
            programme=cls.prog, slug="rev-ed", title="Ed", year=2025, issuing_body="Test"
        )
        phase = ProfessionalPhase.objects.create(
            edition=cls.ed, slug="p1", name="Phase 1", ordinal=1
        )
        subj = Subject.objects.create(
            edition=cls.ed, phase=phase, code="SY", name="Synthetic", sort_order=1
        )
        topic = Topic.objects.create(subject=subj, seq=1, title="Shapes")
        cls.comp = Competency.objects.create(
            edition=cls.ed,
            subject=subj,
            topic=topic,
            code="SY1.1",
            wording="Identify synthetic markers",
            source_wording="Identify synthetic markers",
        )

        cls.course = Course.objects.create(title="Rev Course", instructor=cls.fac)
        cls.course.students.add(cls.s1)
        cls.lesson = Lesson.objects.create(
            course=cls.course, title="Rev Lesson", body="Synthetic", published=True
        )
        cls.q_mcq = Question.objects.create(
            lesson=cls.lesson,
            question_type=Question.TYPE_MCQ,
            objective="MCQ obj",
            prompt="Which option is synthetic B?",
            option_a="Option A",
            option_b="Option B",
            option_c="Option C",
            correct="B",
            explanation="SYNTH_EXPL_MCQ_SECRET",
        )
        cls.q_mcq.competencies.add(cls.comp)

        cls.q_struct = Question.objects.create(
            lesson=cls.lesson,
            question_type=Question.TYPE_STRUCTURED,
            objective="Struct obj",
            prompt="Describe the synthetic order.",
            expected_keywords="circle, triangle",
            model_answer="SYNTH_MODEL_ANSWER_SECRET",
            explanation="SYNTH_EXPL_STRUCT_SECRET",
        )

        cls.q_img_mcq = Question(
            lesson=cls.lesson,
            question_type=Question.TYPE_MCQ,
            objective="Image MCQ obj",
            prompt="Identify the colour block.",
            option_a="Teal",
            option_b="Red",
            option_c="Blue",
            correct="A",
            image_alt="Synthetic solid teal square",
            explanation="SYNTH_EXPL_IMG_MCQ",
        )
        cls.q_img_mcq.image.save("img_mcq.png", ContentFile(_make_png((0, 118, 106))), save=True)

        cls.q_hs1 = Question(
            lesson=cls.lesson,
            question_type=Question.TYPE_HOTSPOT,
            objective="Hotspot 1",
            prompt="Locate the first synthetic marker.",
            image_alt="Synthetic diagram one with shapes",
            hotspot_json={
                "target_id": "hs1_target_secret",
                "spots": [
                    {"id": "hs1_a", "x": 20, "y": 30, "clue": "Upper left"},
                    {"id": "hs1_target_secret", "x": 75, "y": 65, "clue": "Lower right"},
                ],
            },
            explanation="SYNTH_EXPL_HS1_SECRET",
        )
        cls.q_hs1.image.save("hs1.png", ContentFile(_make_png((10, 80, 120))), save=True)

        cls.q_hs2 = Question(
            lesson=cls.lesson,
            question_type=Question.TYPE_HOTSPOT,
            objective="Hotspot 2",
            prompt="Locate the second synthetic marker.",
            image_alt="Synthetic diagram two with shapes",
            hotspot_json={
                "target_id": "hs2_target_secret",
                "spots": [
                    {"id": "hs2_target_secret", "x": 30, "y": 40, "clue": "Center left"},
                    {"id": "hs2_b", "x": 80, "y": 25, "clue": "Upper right"},
                ],
            },
            explanation="SYNTH_EXPL_HS2_SECRET",
        )
        cls.q_hs2.image.save("hs2.png", ContentFile(_make_png((120, 60, 20))), save=True)
        cls.url = reverse("revision_queue")

    def _make_due_card(self, student, question, *, box=1, due=None):
        return RevisionCardState.objects.create(
            student=student,
            question=question,
            box=box,
            next_due_at=due or (timezone.now() - timedelta(minutes=5)),
        )

    def _post_card(self, card, answer, *, token=None, version=None, question_id=None, card_id=None):
        return self.client.post(
            self.url,
            {
                "card_id": card.pk if card_id is None else card_id,
                "question_id": card.question_id if question_id is None else question_id,
                "question_version": card.question.version if version is None else version,
                "review_token": make_review_token(card) if token is None else token,
                "answer": answer,
            },
            follow=True,
        )

    def test_post_never_creates_cards_or_mutates_future_or_foreign_cards(self):
        self.client.force_login(self.s1)
        # Missing card with incorrect answer creates NOTHING and leaks no explanation
        resp = self.client.post(
            self.url,
            {
                "card_id": 99999,
                "question_id": self.q_mcq.pk,
                "question_version": self.q_mcq.version,
                "review_token": "forged",
                "answer": "A",
            },
            follow=True,
        )
        self.assertEqual(RevisionCardState.objects.count(), 0)
        self.assertNotContains(resp, "SYNTH_EXPL_MCQ_SECRET")

        # Future card cannot be consumed via POST (even with matching token)
        future_card = self._make_due_card(
            self.s1, self.q_mcq, box=2, due=timezone.now() + timedelta(days=3)
        )
        orig_due = future_card.next_due_at
        resp = self._post_card(future_card, "B")
        future_card.refresh_from_db()
        self.assertEqual(future_card.box, 2)
        self.assertEqual(future_card.next_due_at, orig_due)
        self.assertNotContains(resp, "SYNTH_EXPL_MCQ_SECRET")

        # Another learner's card cannot be read or consumed
        s2_card = self._make_due_card(self.s2, self.q_struct, box=1)
        orig_s2_due = s2_card.next_due_at
        resp = self._post_card(s2_card, "circle triangle")
        s2_card.refresh_from_db()
        self.assertEqual(s2_card.box, 1)
        self.assertEqual(s2_card.next_due_at, orig_s2_due)
        self.assertNotContains(resp, "SYNTH_EXPL_STRUCT_SECRET")

    def test_malformed_ids_and_missing_tokens_fail_safely(self):
        card = self._make_due_card(self.s1, self.q_mcq)
        orig_due = card.next_due_at
        self.client.force_login(self.s1)
        for payload in (
            {"card_id": "abc", "question_id": self.q_mcq.pk, "question_version": 1, "review_token": "x", "answer": "B"},
            {"card_id": card.pk, "question_id": "xyz", "question_version": 1, "review_token": "x", "answer": "B"},
            {"card_id": card.pk, "question_id": self.q_mcq.pk, "question_version": "bad", "review_token": "x", "answer": "B"},
            {"card_id": card.pk, "question_id": self.q_mcq.pk, "question_version": 1, "review_token": "", "answer": "B"},
            {"card_id": -1, "question_id": self.q_mcq.pk, "question_version": 1, "review_token": "x", "answer": "B"},
        ):
            with self.subTest(payload=payload):
                resp = self.client.post(self.url, payload, follow=True)
                self.assertEqual(resp.status_code, 200)
                self.assertNotContains(resp, "SYNTH_EXPL_MCQ_SECRET")
        card.refresh_from_db()
        self.assertEqual(card.box, 1)
        self.assertEqual(card.next_due_at, orig_due)

    def test_duplicate_tabs_and_replay_after_later_review_advance_only_once(self):
        card = self._make_due_card(self.s1, self.q_mcq, box=1)
        tok_tab1 = make_review_token(card)
        tok_tab2 = tok_tab1
        self.client.force_login(self.s1)

        # Tab 1 succeeds
        r1 = self._post_card(card, "B", token=tok_tab1)
        self.assertContains(r1, "Moved from Box 1 to Box 2")
        self.assertContains(r1, "SYNTH_EXPL_MCQ_SECRET")
        card.refresh_from_db()
        self.assertEqual(card.box, 2)
        due_after_1 = card.next_due_at

        # Tab 2 with exact same token does NOT advance or disclose feedback
        r2 = self._post_card(card, "B", token=tok_tab2)
        self.assertContains(r2, "No changes were saved")
        self.assertNotContains(r2, "SYNTH_EXPL_MCQ_SECRET")
        card.refresh_from_db()
        self.assertEqual(card.box, 2)
        self.assertEqual(card.next_due_at, due_after_1)

        # Later, card becomes due again and is reviewed validly
        card.next_due_at = timezone.now() - timedelta(minutes=1)
        card.save(update_fields=["next_due_at", "updated"])
        tok_later = make_review_token(card)
        r3 = self._post_card(card, "B", token=tok_later)
        self.assertContains(r3, "Moved from Box 2 to Box 3")
        card.refresh_from_db()
        self.assertEqual(card.box, 3)

        # Replaying old tab1 token even when card is due again MUST fail!
        card.next_due_at = timezone.now() - timedelta(minutes=1)
        card.save(update_fields=["next_due_at", "updated"])
        due_before_replay = card.next_due_at
        r4 = self._post_card(card, "B", token=tok_tab1)
        self.assertContains(r4, "No changes were saved")
        self.assertNotContains(r4, "SYNTH_EXPL_MCQ_SECRET")
        card.refresh_from_db()
        self.assertEqual(card.box, 3)
        self.assertEqual(card.next_due_at, due_before_replay)

    def test_content_edit_between_get_and_post_blocks_mutation_and_feedback(self):
        card = self._make_due_card(self.s1, self.q_mcq, box=2)
        old_token = make_review_token(card)
        old_version = self.q_mcq.version
        orig_due = card.next_due_at
        self.q_mcq.prompt = "Updated question text?"
        self.q_mcq.explanation = "UPDATED_SECRET_EXPL"
        self.q_mcq.save()

        self.client.force_login(self.s1)
        resp = self._post_card(card, "B", token=old_token, version=old_version)
        self.assertContains(resp, "updated after you opened")
        self.assertNotContains(resp, "UPDATED_SECRET_EXPL")
        card.refresh_from_db()
        self.assertEqual(card.box, 2)
        self.assertEqual(card.next_due_at, orig_due)

    def test_exact_due_boundary_and_timezone_awareness(self):
        ref_ist = datetime(2026, 6, 15, 10, 0, 0, tzinfo=dt_timezone(timedelta(hours=5, minutes=30)))
        ref_utc = ref_ist.astimezone(dt_timezone.utc)
        card = self._make_due_card(self.s1, self.q_mcq, box=1, due=ref_utc)

        # 1 microsecond early -> not due
        self.assertEqual(due_revision_cards(self.s1, now=ref_ist - timedelta(microseconds=1)), [])
        early = submit_revision_review(
            self.s1,
            card_id=card.pk,
            question_id=card.question_id,
            question_version=card.question.version,
            review_token=make_review_token(card),
            raw_answer="B",
            now=ref_ist - timedelta(microseconds=1),
        )
        self.assertEqual(early["status"], "not_due")

        # Exact due instant across timezone offset -> due and accepted
        self.assertEqual(len(due_revision_cards(self.s1, now=ref_ist)), 1)
        exact = submit_revision_review(
            self.s1,
            card_id=card.pk,
            question_id=card.question_id,
            question_version=card.question.version,
            review_token=make_review_token(card),
            raw_answer="B",
            now=ref_ist,
        )
        self.assertEqual(exact["status"], "recorded")
        self.assertEqual(exact["new_box"], 2)
        self.assertEqual(exact["next_due_at"], ref_utc + timedelta(days=LEITNER_INTERVALS_DAYS[2]))

    def test_box_cap_and_incorrect_reset_and_invalid_hotspot_answer(self):
        card = self._make_due_card(self.s1, self.q_hs1, box=5)
        now = timezone.now()
        res_cap = submit_revision_review(
            self.s1,
            card_id=card.pk,
            question_id=card.question_id,
            question_version=card.question.version,
            review_token=make_review_token(card),
            raw_answer="hs1_target_secret",
            now=now,
        )
        self.assertEqual(res_cap["status"], "recorded")
        self.assertEqual(res_cap["new_box"], 5)

        # Invalid spot id must NOT consume card as incorrect
        card.next_due_at = now - timedelta(seconds=1)
        card.save(update_fields=["next_due_at", "updated"])
        bad = submit_revision_review(
            self.s1,
            card_id=card.pk,
            question_id=card.question_id,
            question_version=card.question.version,
            review_token=make_review_token(card),
            raw_answer="nonexistent_spot",
            now=now,
        )
        self.assertEqual(bad["status"], "invalid_answer")
        card.refresh_from_db()
        self.assertEqual(card.box, 5)

        # Valid wrong spot resets to Box 1
        wrong = submit_revision_review(
            self.s1,
            card_id=card.pk,
            question_id=card.question_id,
            question_version=card.question.version,
            review_token=make_review_token(card),
            raw_answer="hs1_a",
            now=now,
        )
        self.assertEqual(wrong["status"], "recorded")
        self.assertEqual(wrong["new_box"], 1)

    def test_retired_lesson_and_enrolment_loss_hide_and_block(self):
        card = self._make_due_card(self.s1, self.q_mcq)
        tok = make_review_token(card)
        self.client.force_login(self.s1)

        # Unpublish lesson
        self.lesson.published = False
        self.lesson.save(update_fields=["published"])
        self.assertEqual(due_revision_cards(self.s1), [])
        resp = self._post_card(card, "B", token=tok)
        self.assertNotContains(resp, "SYNTH_EXPL_MCQ_SECRET")
        card.refresh_from_db()
        self.assertEqual(card.box, 1)

        # Republish but drop enrolment
        self.lesson.published = True
        self.lesson.save(update_fields=["published"])
        self.course.students.remove(self.s1)
        self.assertEqual(due_revision_cards(self.s1), [])
        resp = self._post_card(card, "B", token=tok)
        self.assertNotContains(resp, "SYNTH_EXPL_MCQ_SECRET")

    def test_replay_old_attempt_after_manual_review_does_not_corrupt_card(self):
        t0 = timezone.now() - timedelta(days=5)
        att = Attempt.objects.create(
            student=self.s1,
            lesson=self.lesson,
            score=0,
            answers=[{"question_id": self.q_mcq.pk, "passed": False}],
        )
        record_attempt_revision_outcomes(att, now=t0)
        card = RevisionCardState.objects.get(student=self.s1, question=self.q_mcq)
        self.assertEqual(card.box, 1)

        # Manual review advances to Box 2 and overwrites last_answer_token
        res = submit_revision_review(
            self.s1,
            card_id=card.pk,
            question_id=card.question_id,
            question_version=card.question.version,
            review_token=make_review_token(card),
            raw_answer="B",
            now=t0 + timedelta(days=2),
        )
        self.assertEqual(res["new_box"], 2)

        # Reprocessing the same attempt MUST be a no-op
        record_attempt_revision_outcomes(att, now=t0 + timedelta(days=3))
        card.refresh_from_db()
        self.assertEqual(card.box, 2)

        # A newer legitimate retake creates a new Attempt.pk and DOES update the card
        att2 = Attempt.objects.create(
            student=self.s1,
            lesson=self.lesson,
            score=0,
            answers=[{"question_id": self.q_mcq.pk, "passed": False}],
        )
        record_attempt_revision_outcomes(att2, now=t0 + timedelta(days=3))
        card.refresh_from_db()
        self.assertEqual(card.box, 1)
        self.assertEqual(card.last_attempt_id, att2.pk)

    def test_practice_set_never_creates_attempt_or_revision_card(self):
        self.client.force_login(self.s1)
        pset = PracticeSet.objects.create(owner=self.s1, title="Formative", question_count=5)
        take_url = reverse("practice_set_take", args=[pset.pk])
        page = self.client.get(take_url)
        self.assertIn("no-store", page["Cache-Control"])
        self.client.post(
            take_url,
            {
                "question_versions": page.context["question_versions_json"],
                str(self.q_mcq.pk): "A",  # wrong answer
                str(self.q_struct.pk): "wrong",
                str(self.q_img_mcq.pk): "B",
                str(self.q_hs1.pk): "hs1_a",
                str(self.q_hs2.pk): "hs2_b",
            },
        )
        self.assertEqual(Attempt.objects.count(), 0)
        self.assertEqual(RevisionCardState.objects.count(), 0)

    def test_visual_revision_queue_assets_no_disclosure_and_query_count(self):
        self.client.force_login(self.s1)
        # Empty queue stays lightweight: no spotter bundle or widgets.css
        empty = self.client.get(self.url)
        self.assertIn("no-store", empty["Cache-Control"])
        self.assertNotContains(empty, "spotter.bundle.js")
        self.assertNotContains(empty, "widgets.css")

        # Image MCQ only: displays image, does NOT load spotter bundle
        c_img = self._make_due_card(self.s1, self.q_img_mcq)
        img_page = self.client.get(self.url)
        self.assertContains(img_page, reverse("question_image", args=[self.q_img_mcq.pk]))
        self.assertContains(img_page, "Synthetic solid teal square")
        self.assertNotContains(img_page, "spotter.bundle.js")
        self.assertNotContains(img_page, "SYNTH_EXPL_IMG_MCQ")

        # Two hotspot cards on the same page
        self._make_due_card(self.s1, self.q_hs1)
        self._make_due_card(self.s1, self.q_hs2)
        self._make_due_card(self.s1, self.q_mcq)
        self._make_due_card(self.s1, self.q_struct)

        page = self.client.get(self.url)
        self.assertContains(page, "spotter.bundle.js")
        self.assertContains(page, "widgets.css")
        self.assertContains(page, reverse("question_image", args=[self.q_hs1.pk]))
        self.assertContains(page, reverse("question_image", args=[self.q_hs2.pk]))
        self.assertContains(page, "Leave due for later")
        self.assertContains(page, "<noscript>")
        # Answer metadata and explanations MUST NOT appear pre-submission
        self.assertNotContains(page, "target_id")
        self.assertNotContains(page, "SYNTH_EXPL_HS1_SECRET")
        self.assertNotContains(page, "SYNTH_EXPL_HS2_SECRET")
        self.assertNotContains(page, "SYNTH_EXPL_MCQ_SECRET")
        self.assertNotContains(page, "SYNTH_EXPL_STRUCT_SECRET")
        self.assertNotContains(page, "SYNTH_MODEL_ANSWER_SECRET")

        # Image endpoint requires access and sets private, no-store
        img_resp = self.client.get(reverse("question_image", args=[self.q_hs1.pk]))
        self.assertEqual(img_resp.status_code, 200)
        self.assertIn("no-store", img_resp["Cache-Control"])
        self.assertTrue(b"".join(img_resp.streaming_content).startswith(b"\x89PNG"))
        if getattr(img_resp, "file_to_stream", None):
            img_resp.file_to_stream.close()

        # Submitting one card keeps the other cards due and usable
        resp = self._post_card(c_img, "A")
        self.assertContains(resp, "Identify the colour block")
        self.assertContains(resp, "Locate the first synthetic marker")
        self.assertContains(resp, "Locate the second synthetic marker")

        # Unrelated learner cannot access image or cards
        self.client.force_login(self.s2)
        self.assertEqual(self.client.get(reverse("question_image", args=[self.q_hs1.pk])).status_code, 404)
        self.assertContains(self.client.get(self.url), "Nothing due for revision")

    def test_revision_queue_no_per_card_query_growth(self):
        self.client.force_login(self.s1)
        self._make_due_card(self.s1, self.q_mcq)
        with self.assertNumQueries(8):
            # session, user, cards COUNT, cards page (+lesson join), prefetch competencies,
            # prefetch editions, plus 2 role_context queries.
            self.client.get(self.url)

        self._make_due_card(self.s1, self.q_img_mcq)
        self._make_due_card(self.s1, self.q_hs1)
        self._make_due_card(self.s1, self.q_hs2)
        with self.assertNumQueries(8):
            self.client.get(self.url)

    def test_revision_queue_defer_and_pagination_preserve_schedule(self):
        # Create 22 distinct due questions so cards #21-22 sit behind the first page limit.
        extra_cards = []
        base_due = timezone.now() - timedelta(hours=2)
        for i in range(22):
            q = Question.objects.create(
                lesson=self.lesson,
                question_type=Question.TYPE_MCQ,
                objective=f"Obj {i}",
                prompt=f"Synthetic due question #{i + 1}",
                option_a="A",
                option_b="B",
                option_c="C",
                correct="A",
                explanation=f"EXPL_{i}",
            )
            c = RevisionCardState.objects.create(
                student=self.s1,
                question=q,
                box=1,
                next_due_at=base_due + timedelta(seconds=i),
                last_result=RevisionCardState.RESULT_INCORRECT,
            )
            extra_cards.append(c)

        self.client.force_login(self.s1)
        p1 = self.client.get(self.url)
        self.assertEqual(p1.context["total_due"], 22)
        self.assertEqual(len(p1.context["cards"]), 20)
        self.assertContains(p1, "<h3>Synthetic due question #1</h3>")
        self.assertNotContains(p1, "<h3>Synthetic due question #22</h3>")
        self.assertContains(p1, "?page=2")

        # Page 2 reaches cards #21 and #22 directly
        p2 = self.client.get(f"{self.url}?page=2")
        self.assertContains(p2, "<h3>Synthetic due question #21</h3>")
        self.assertContains(p2, "<h3>Synthetic due question #22</h3>")

        # Deferring card #1 hides it from the queue WITHOUT changing its schedule
        first_card = extra_cards[0]
        orig_due = first_card.next_due_at
        orig_box = first_card.box
        orig_updated = first_card.updated
        deferred = self.client.get(f"{self.url}?skip={first_card.pk}")
        self.assertNotContains(deferred, "<h3>Synthetic due question #1</h3>")
        self.assertContains(deferred, "<h3>Synthetic due question #2</h3>")
        self.assertContains(deferred, "<h3>Synthetic due question #21</h3>")
        self.assertContains(deferred, "Show deferred cards")
        self.assertEqual(deferred.context["deferred_count"], 1)
        first_card.refresh_from_db()
        self.assertEqual(first_card.next_due_at, orig_due)
        self.assertEqual(first_card.box, orig_box)
        self.assertEqual(first_card.updated, orig_updated)

        # Deferring ALL due cards shows recovery empty state
        all_skip = ",".join(str(c.pk) for c in extra_cards)
        empty_def = self.client.get(f"{self.url}?skip={all_skip}")
        self.assertContains(empty_def, "currently deferred for later")
        self.assertContains(empty_def, "Show deferred cards again")

    def test_mobile_nav_disclosure_present_on_dashboards_not_homepage(self):
        # Public homepage unchanged (no dashboard sidebar disclosure)
        home = self.client.get(reverse("home"))
        self.assertNotContains(home, "dash-nav-details")

        # Student dashboard: collapsed disclosure with role links intact
        self.client.force_login(self.s1)
        stu = self.client.get(reverse("student_dashboard"))
        self.assertContains(stu, '<details class="dash-nav-details">')
        self.assertContains(stu, "Student learning")
        self.assertContains(stu, "Profile &amp; password")

        # Faculty dashboard
        fac = get_user_model().objects.create_user("fac-nav", is_staff=True)
        from .roles import ensure_faculty_group
        ensure_faculty_group().user_set.add(fac)
        self.client.force_login(fac)
        fresp = self.client.get(reverse("faculty_dashboard"))
        self.assertContains(fresp, '<details class="dash-nav-details">')
        self.assertContains(fresp, "Faculty workspace")

        # Admin dashboard
        adm = get_user_model().objects.create_superuser("adm-nav", "adm@example.org", "synth-pw")
        self.client.force_login(adm)
        aresp = self.client.get(reverse("admin_dashboard"))
        self.assertContains(aresp, '<details class="dash-nav-details">')
        self.assertContains(aresp, "Administrator console")

    def test_dashboard_due_count_matches_queue_across_sizes_and_access(self):
        from re import findall

        def _assert_dash_count(expected):
            resp = self.client.get(reverse("student_dashboard"))
            html = resp.content.decode()
            self.assertEqual(resp.context["due_revision_count"], expected)
            self.assertLessEqual(len(resp.context["due_revision_cards"]), 5)
            if expected == 0:
                self.assertNotIn("Revision queue (", html)
                self.assertNotIn("Revision due (", html)
            else:
                self.assertEqual(findall(r"Revision queue \((\d+) due\)", html), [str(expected)])
                self.assertEqual(findall(r"Revision due \((\d+)\)", html), [str(expected)])

        self.client.force_login(self.s1)
        _assert_dash_count(0)

        # Future-dated card and another student's due card must NOT count
        future_q = Question.objects.create(
            lesson=self.lesson, question_type=Question.TYPE_MCQ, prompt="Future",
            option_a="A", option_b="B", option_c="C", correct="A", objective="F",
        )
        RevisionCardState.objects.create(
            student=self.s1, question=future_q, box=1,
            next_due_at=timezone.now() + timedelta(days=2),
            last_result=RevisionCardState.RESULT_INCORRECT,
        )
        self._make_due_card(self.s2, self.q_mcq)
        _assert_dash_count(0)

        created = []
        base_due = timezone.now() - timedelta(hours=3)
        for i in range(22):
            q = Question.objects.create(
                lesson=self.lesson, question_type=Question.TYPE_MCQ, prompt=f"Due {i + 1}",
                option_a="A", option_b="B", option_c="C", correct="A", objective=f"O{i + 1}",
            )
            c = RevisionCardState.objects.create(
                student=self.s1, question=q, box=1,
                next_due_at=base_due + timedelta(seconds=i),
                last_result=RevisionCardState.RESULT_INCORRECT,
            )
            created.append(c)
            if i + 1 in (1, 5, 6, 22):
                _assert_dash_count(i + 1)

        # Completing one review reduces dashboard & queue count to 21
        res = submit_revision_review(
            self.s1,
            card_id=created[0].pk,
            question_id=created[0].question_id,
            question_version=created[0].question.version,
            review_token=make_review_token(created[0]),
            raw_answer="A",
            now=timezone.now(),
        )
        self.assertEqual(res["status"], "recorded")
        _assert_dash_count(21)

        # Deferring leaves dashboard overall count unchanged
        self.client.get(f"{self.url}?skip={created[1].pk}")
        _assert_dash_count(21)

        # Losing enrolment drops dashboard count to 0
        self.course.students.remove(self.s1)
        _assert_dash_count(0)

    def test_defer_and_submissions_preserve_later_page_and_clamp_on_empty(self):
        cards = []
        base_due = timezone.now() - timedelta(hours=3)
        for i in range(22):
            q = Question.objects.create(
                lesson=self.lesson, question_type=Question.TYPE_MCQ, prompt=f"Queue Card {i + 1}",
                option_a="A", option_b="B", option_c="C", correct="A", objective=f"Q{i + 1}",
            )
            cards.append(
                RevisionCardState.objects.create(
                    student=self.s1, question=q, box=1,
                    next_due_at=base_due + timedelta(seconds=i),
                    last_result=RevisionCardState.RESULT_INCORRECT,
                )
            )
        self.client.force_login(self.s1)

        # Invalid page parameters default safely
        self.assertEqual(self.client.get(self.url, {"page": "abc"}).context["page_obj"].number, 1)
        self.assertEqual(self.client.get(self.url, {"page": "-5"}).context["page_obj"].number, 1)
        self.assertEqual(self.client.get(self.url, {"page": "999"}).context["page_obj"].number, 2)

        # Deferring card 21 on page 2 keeps the learner on page 2 with card 22 visible
        p2 = self.client.get(self.url, {"page": 2})
        c21, c22 = p2.context["cards"]
        self.assertIn("page=2", c21["defer_url"])
        after_defer_21 = self.client.get(c21["defer_url"], follow=True)
        self.assertEqual(after_defer_21.context["page_obj"].number, 2)
        self.assertContains(after_defer_21, "Queue Card 22")
        self.assertContains(after_defer_21, "22 due total unchanged")

        # Deferring card 22 (now sole card on page 2) clamps cleanly to page 1
        only_c22 = after_defer_21.context["cards"][0]
        after_defer_22 = self.client.get(only_c22["defer_url"], follow=True)
        self.assertEqual(after_defer_22.context["page_obj"].number, 1)
        self.assertEqual(after_defer_22.context["deferred_count"], 2)

        # Show deferred cards restores all 22 cards cleanly
        restored = self.client.get(self.url)
        self.assertEqual(restored.context["total_due"], 22)
        self.assertEqual(restored.context["deferred_count"], 0)

        # Reviewing card 21 (correct) on page 2 preserves page 2 and leaves card 22 visible
        p2 = self.client.get(self.url, {"page": 2})
        c21_item, c22_item = p2.context["cards"]
        r_ok = self.client.post(
            self.url,
            {
                "card_id": c21_item["card"].pk,
                "question_id": c21_item["question"].pk,
                "question_version": c21_item["question"].version,
                "review_token": c21_item["review_token"],
                "page": "2",
                "answer": "A",
            },
            follow=True,
        )
        self.assertEqual(r_ok.context["page_obj"].number, 2)
        self.assertContains(r_ok, "Queue Card 22")

        # Stale two-tab submission of card 21 preserves page 2 without mutating state
        stale_r = self.client.post(
            self.url,
            {
                "card_id": c21_item["card"].pk,
                "question_id": c21_item["question"].pk,
                "question_version": c21_item["question"].version,
                "review_token": c21_item["review_token"],
                "page": "2",
                "answer": "A",
            },
            follow=True,
        )
        self.assertEqual(stale_r.context["page_obj"].number, 2)
        self.assertContains(stale_r, "Queue Card 22")

        # Reviewing card 22 (incorrect) empties page 2 and redirects cleanly to page 1
        c22_cur = stale_r.context["cards"][0]
        r_inc = self.client.post(
            self.url,
            {
                "card_id": c22_cur["card"].pk,
                "question_id": c22_cur["question"].pk,
                "question_version": c22_cur["question"].version,
                "review_token": c22_cur["review_token"],
                "page": "2",
                "answer": "B",
            },
            follow=True,
        )
        self.assertEqual(r_inc.context["page_obj"].number, 1)
        self.assertEqual(r_inc.context["total_due"], 20)
        cards[21].refresh_from_db()
        self.assertEqual(cards[21].box, 1)

        # Bounded skip list (>100 IDs) handled safely
        many_skip = ",".join(str(i) for i in range(1, 150))
        r_cap = self.client.get(self.url, {"skip": many_skip})
        self.assertEqual(r_cap.status_code, 200)
        self.assertTrue(r_cap.context["skip_limit_reached"])
