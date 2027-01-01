"""Tests for MBBS-041 & MBBS-045: 4/5-opt MCQs, image/hotspot questions, competency tags, and immutable snapshots."""

import json
import struct
import zlib

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .forms import QuestionForm
from .models import (
    Attempt,
    Competency,
    Course,
    CurriculumEdition,
    Lesson,
    ProfessionalPhase,
    Programme,
    Question,
    Subject,
    Topic,
)
from .roles import ensure_faculty_group


def make_png_bytes(width=32, height=32, rgb=(0, 118, 106)):
    def chunk(tag, data):
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    raw = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw))
        + chunk(b"IEND", b"")
    )


class AssessmentExtensionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.faculty = users.create_user("fac-m41", is_staff=True)
        cls.other_faculty = users.create_user("fac2-m41", is_staff=True)
        grp = ensure_faculty_group()
        cls.faculty.groups.add(grp)
        cls.other_faculty.groups.add(grp)
        cls.student = users.create_user("stu-m41")
        cls.outsider = users.create_user("out-m41")

        cls.prog = Programme.objects.create(slug="mbbs", name="MBBS", short_name="MBBS")
        cls.ed = CurriculumEdition.objects.create(
            programme=cls.prog, slug="cbme-2018", title="CBME 2018", year=2018, issuing_body="MCI"
        )
        p1 = ProfessionalPhase.objects.create(edition=cls.ed, slug="p1", name="Phase I", ordinal=1)
        subj = Subject.objects.create(edition=cls.ed, phase=p1, code="AN", name="Anatomy", sort_order=1)
        topic = Topic.objects.create(subject=subj, seq=1, title="Terminology")
        cls.comp = Competency.objects.create(
            edition=cls.ed, subject=subj, topic=topic, code="AN1.1", wording="Planes", source_wording="Planes"
        )
        cls.inactive_comp = Competency.objects.create(
            edition=cls.ed, subject=subj, topic=topic, code="AN1.9", wording="Inactive", source_wording="Inactive", is_active=False
        )

        cls.course = Course.objects.create(title="Synthetic AN Course", instructor=cls.faculty)
        cls.course.students.add(cls.student)
        cls.lesson = Lesson.objects.create(
            course=cls.course, title="Planes Lesson", body="Synthetic body", published=True
        )

    def test_three_four_five_option_mcq_validation_and_editing(self):
        # 5-option valid MCQ with option E correct
        q5 = Question(
            lesson=self.lesson,
            question_type=Question.TYPE_MCQ,
            objective="5-opt obj",
            prompt="Which synthetic option is fifth?",
            option_a="One",
            option_b="Two",
            option_c="Three",
            option_d="Four",
            option_e="Five",
            correct="E",
            explanation="Five is option E.",
        )
        q5.full_clean()
        q5.save()
        q5.competencies.add(self.comp)
        self.assertEqual(list(q5.options.keys()), ["A", "B", "C", "D", "E"])

        # Missing middle choice D while E populated -> rejected
        bad_gap = QuestionForm(
            data={
                "question_type": "mcq",
                "objective": "Gap",
                "prompt": "Gap prompt",
                "option_a": "A",
                "option_b": "B",
                "option_c": "C",
                "option_d": "",
                "option_e": "E",
                "correct": "E",
                "explanation": "Exp",
            }
        )
        self.assertFalse(bad_gap.is_valid())
        self.assertIn("option_d", bad_gap.errors)

        # Correct key pointing to absent option D -> rejected
        bad_key = QuestionForm(
            data={
                "question_type": "mcq",
                "objective": "Key",
                "prompt": "Key prompt",
                "option_a": "A",
                "option_b": "B",
                "option_c": "C",
                "option_d": "",
                "option_e": "",
                "correct": "D",
                "explanation": "Exp",
            }
        )
        self.assertFalse(bad_key.is_valid())
        self.assertIn("correct", bad_key.errors)

        # Inactive competency rejected in form
        bad_comp = QuestionForm(
            data={
                "question_type": "mcq",
                "objective": "Tag",
                "prompt": "Tag prompt",
                "option_a": "A",
                "option_b": "B",
                "option_c": "C",
                "correct": "A",
                "competencies": [self.inactive_comp.pk],
                "explanation": "Exp",
            }
        )
        self.assertFalse(bad_comp.is_valid())
        self.assertIn("competencies", bad_comp.errors)

        # Edit existing 5-option down to 3-option cleanly
        edit_form = QuestionForm(
            instance=q5,
            data={
                "question_type": "mcq",
                "objective": "3-opt obj",
                "prompt": "Now three options",
                "option_a": "One",
                "option_b": "Two",
                "option_c": "Three",
                "option_d": "",
                "option_e": "",
                "correct": "B",
                "competencies": [self.comp.pk],
                "explanation": "Updated.",
            },
        )
        self.assertTrue(edit_form.is_valid(), edit_form.errors)
        q5 = edit_form.save()
        self.assertEqual(list(q5.options.keys()), ["A", "B", "C"])
        self.assertEqual(q5.version, 2)

    def test_image_validation_permission_serving_and_hotspot_no_leak(self):
        png = SimpleUploadedFile("demo.png", make_png_bytes(48, 36), content_type="image/png")
        svg = SimpleUploadedFile("bad.svg", b"<svg onload='alert(1)'></svg>", content_type="image/svg+xml")
        fake_png = SimpleUploadedFile("fake.png", b"not really a png file at all", content_type="image/png")

        # SVG and spoofed PNG rejected
        for bad_img in (svg, fake_png):
            f = QuestionForm(
                data={
                    "question_type": "mcq",
                    "objective": "Img",
                    "prompt": "Img prompt",
                    "option_a": "A",
                    "option_b": "B",
                    "option_c": "C",
                    "correct": "A",
                    "image_alt": "Synthetic illustration",
                    "explanation": "Exp",
                },
                files={"image": bad_img},
            )
            self.assertFalse(f.is_valid())
            self.assertIn("image", f.errors)

        # Valid hotspot question via faculty view
        self.client.force_login(self.faculty)
        hs_payload = json.dumps(
            {
                "target_id": "secret_target_xyz",
                "spots": [
                    {"id": "secret_target_xyz", "x": 28, "y": 40, "clue": "upper-left"},
                    {"id": "distractor_spot", "x": 72, "y": 60, "clue": "lower-right"},
                ],
            }
        )
        resp = self.client.post(
            reverse("faculty_lesson_questions", args=[self.lesson.pk]),
            {
                "question_type": "hotspot",
                "objective": "Hotspot obj",
                "prompt": "Click the upper-left synthetic oval.",
                "image": png,
                "image_alt": "Synthetic geometric diagram with two regions",
                "hotspot_json_text": hs_payload,
                "competencies": [self.comp.pk],
                "explanation": "Upper-left oval is the target.",
            },
        )
        self.assertEqual(resp.status_code, 302)
        hq = Question.objects.get(lesson=self.lesson, question_type=Question.TYPE_HOTSPOT)

        # Image serving permission checks
        self.client.logout()
        self.assertEqual(self.client.get(reverse("question_image", args=[hq.pk])).status_code, 404)
        self.client.force_login(self.outsider)
        self.assertEqual(self.client.get(reverse("question_image", args=[hq.pk])).status_code, 404)
        self.client.force_login(self.other_faculty)
        self.assertEqual(self.client.get(reverse("question_image", args=[hq.pk])).status_code, 404)
        self.client.force_login(self.student)
        img_resp = self.client.get(reverse("question_image", args=[hq.pk]))
        self.assertEqual(img_resp.status_code, 200)
        self.assertEqual(img_resp["Cache-Control"], "private, no-store")
        self.assertEqual(img_resp["X-Content-Type-Options"], "nosniff")
        if hasattr(img_resp, "file_to_stream") and img_resp.file_to_stream:
            img_resp.file_to_stream.close()

        # Pre-submission HTML MUST NOT expose "target_id" or reveal which marker is correct
        quiz_get = self.client.get(reverse("quiz", args=[self.lesson.pk]))
        self.assertEqual(quiz_get.status_code, 200)
        html_body = quiz_get.content.decode("utf-8")
        self.assertNotIn("target_id", html_body)
        self.assertNotIn("Upper-left oval is the target", html_body)

        # Server-side grading accepts right hotspot answer
        post_data = {
            str(hq.pk): "secret_target_xyz",
            "question_versions": quiz_get.context["question_versions_json"],
            "submission_token": quiz_get.context["submission_token"],
        }
        submit = self.client.post(reverse("quiz", args=[self.lesson.pk]), post_data)
        self.assertEqual(submit.status_code, 302)
        att = Attempt.objects.get(student=self.student, lesson=self.lesson)
        self.assertEqual(att.score, 1)
        self.assertEqual(att.answers[0]["competency_keys"], ["cbme-2018:AN1.1"])

    def test_historical_snapshot_protection_stale_and_duplicate_guards(self):
        q = Question.objects.create(
            lesson=self.lesson,
            question_type=Question.TYPE_MCQ,
            objective="Original Obj",
            prompt="Original 4-opt prompt?",
            option_a="Alpha",
            option_b="Beta",
            option_c="Gamma",
            option_d="Delta",
            correct="D",
            explanation="Original rationale.",
        )
        q.competencies.add(self.comp)

        self.client.force_login(self.student)
        page = self.client.get(reverse("quiz", args=[self.lesson.pk]))
        token = page.context["submission_token"]
        versions = page.context["question_versions_json"]

        # First submission succeeds
        resp1 = self.client.post(
            reverse("quiz", args=[self.lesson.pk]),
            {str(q.pk): "D", "question_versions": versions, "submission_token": token},
        )
        self.assertEqual(resp1.status_code, 302)
        att = Attempt.objects.get(student=self.student, lesson=self.lesson)
        self.assertEqual(att.score, 1)

        # Duplicate submission with same token redirects to SAME attempt without creating another
        resp_dup = self.client.post(
            reverse("quiz", args=[self.lesson.pk]),
            {str(q.pk): "D", "question_versions": versions, "submission_token": token},
        )
        self.assertEqual(resp_dup.status_code, 302)
        self.assertEqual(Attempt.objects.filter(student=self.student, lesson=self.lesson).count(), 1)

        # Open a second attempt, then instructor edits question BEFORE student submits -> stale rejected!
        page2 = self.client.get(reverse("quiz", args=[self.lesson.pk]))
        q.prompt = "Edited prompt?"
        q.option_d = "Edited Delta"
        q.correct = "A"
        q.explanation = "Edited rationale."
        q.save()
        stale_resp = self.client.post(
            reverse("quiz", args=[self.lesson.pk]),
            {
                str(q.pk): "D",
                "question_versions": page2.context["question_versions_json"],
                "submission_token": page2.context["submission_token"],
            },
        )
        self.assertEqual(stale_resp.status_code, 200)
        self.assertContains(stale_resp, "updated while you had it open")
        self.assertEqual(Attempt.objects.filter(student=self.student, lesson=self.lesson).count(), 1)

        # Instructor deletes the question completely
        q.delete()

        # Learner's historical result page & score MUST remain completely unchanged!
        res = self.client.get(reverse("result", args=[att.pk]))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "1 of 1 correct")
        self.assertContains(res, "Original 4-opt prompt?")
        self.assertContains(res, "Delta")
        self.assertContains(res, "Original rationale.")
        self.assertContains(res, "cbme-2018:AN1.1")

        # Legacy snapshot without competency_keys/question_id still renders cleanly
        legacy = Attempt.objects.create(
            student=self.student,
            lesson=self.lesson,
            score=1,
            answers=[
                {
                    "type": "mcq",
                    "objective": "Legacy obj",
                    "prompt": "Legacy prompt",
                    "selected": "Opt A",
                    "correct": "Opt A",
                    "passed": True,
                    "explanation": "Legacy exp",
                }
            ],
        )
        legacy_res = self.client.get(reverse("result", args=[legacy.pk]))
        self.assertEqual(legacy_res.status_code, 200)
        self.assertContains(legacy_res, "Legacy prompt")

        # Unauthorized faculty cannot edit/delete questions
        q2 = Question.objects.create(
            lesson=self.lesson,
            question_type=Question.TYPE_MCQ,
            objective="Own",
            prompt="P",
            option_a="A",
            option_b="B",
            option_c="C",
            correct="A",
            explanation="E",
        )
        self.client.force_login(self.other_faculty)
        self.assertEqual(self.client.get(reverse("faculty_question_edit", args=[q2.pk])).status_code, 404)
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(reverse("faculty_question_edit", args=[q2.pk])).status_code, 403)
