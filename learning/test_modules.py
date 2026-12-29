import json

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .assistant import answer_query, generate_practice_questions, summarize_text
from .models import (
    Attempt,
    Course,
    CourseResource,
    Lesson,
    LessonProgress,
    Question,
    Simulation,
    SimulationAttempt,
    TutorMessage,
)
from .roles import ensure_faculty_group

User = get_user_model()


class ModulesEndToEndTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo")
        call_command("seed_atlas")
        call_command("seed_curriculum")

        cls.pw = "Medved-Mod-5519!"
        cls.student = User.objects.create_user(
            "mod_student", "ms@medved.local", cls.pw
        )
        cls.other_student = User.objects.create_user(
            "mod_other", "mo@medved.local", cls.pw
        )
        cls.faculty = User.objects.create_user(
            "mod_faculty", "mf@medved.local", cls.pw, is_staff=True
        )
        cls.faculty.groups.add(ensure_faculty_group())

        cls.private_course = Course.objects.create(
            title="Private Cardiology Seminar",
            discipline="medicine",
            subject="Cardiology",
            instructor=cls.faculty,
            open_enrolment=False,
        )
        cls.private_course.students.add(cls.student)
        cls.private_lesson = Lesson.objects.create(
            course=cls.private_course,
            title="Coronary Perfusion",
            atlas_topic="heart",
            published=True,
            body=(
                "The left coronary artery supplies the anterior left ventricle and interventricular septum. "
                "Coronary filling occurs predominantly during ventricular diastole."
            ),
        )
        cls.mcq = Question.objects.create(
            lesson=cls.private_lesson,
            question_type=Question.TYPE_MCQ,
            objective="Identify coronary filling phase",
            prompt="When does coronary perfusion mainly occur?",
            option_a="Ventricular diastole",
            option_b="Isovolumetric contraction",
            option_c="Atrial systole only",
            correct="A",
            explanation="Myocardial relaxation in diastole lowers intramural resistance.",
        )
        cls.structured = Question.objects.create(
            lesson=cls.private_lesson,
            question_type=Question.TYPE_STRUCTURED,
            objective="Explain left coronary distribution",
            prompt="Which cardiac regions are supplied by the left coronary artery?",
            expected_keywords="left ventricle, septum",
            model_answer="The anterior left ventricle and interventricular septum.",
            explanation="Left coronary branches perfuse the anterior left ventricle and septum.",
        )

    def test_library_discipline_filter_and_atlas_resources_privacy(self):
        resp = self.client.get(reverse("library"), {"discipline": "nursing"})
        self.assertContains(resp, "Cardiopulmonary Nursing")

        # Private file download is blocked for unenrolled user, allowed for enrolled student
        res = CourseResource.objects.create(
            course=self.private_course,
            lesson=self.private_lesson,
            atlas_topic="heart",
            title="Private ECG Handout",
            resource_type=CourseResource.KIND_DOCUMENT,
            content="Diastolic coronary flow summary.",
            file=SimpleUploadedFile("ecg.txt", b"Coronary perfusion occurs in diastole."),
            approved_for_ai=True,
        )
        self.client.force_login(self.other_student)
        self.assertEqual(
            self.client.get(reverse("resource_download", args=[res.pk])).status_code, 404
        )
        api_other = self.client.get(
            reverse("atlas_resources_api"), {"topic": "heart"}
        ).json()
        self.assertFalse(
            any(r["title"] == "Private ECG Handout" for r in api_other["resources"])
        )

        self.client.force_login(self.student)
        dl = self.client.get(reverse("resource_download", args=[res.pk]))
        self.assertEqual(dl.status_code, 200)
        self.assertIn(b"Coronary perfusion", b"".join(dl.streaming_content))
        api_student = self.client.get(
            reverse("atlas_resources_api"), {"topic": "heart"}
        ).json()
        self.assertTrue(
            any(r["title"] == "Private ECG Handout" for r in api_student["resources"])
        )

    def test_structured_and_mcq_competency_assessment(self):
        self.client.force_login(self.student)
        # Passing structured answer (includes both keywords) + MCQ
        resp = self.client.post(
            reverse("quiz", args=[self.private_lesson.pk]),
            {
                str(self.mcq.pk): "A",
                str(self.structured.pk): "It supplies the anterior left ventricle and interventricular septum.",
            },
            follow=True,
        )
        self.assertContains(resp, "2 of 2 correct")
        self.assertContains(resp, "Competency check passed")
        att = Attempt.objects.get(student=self.student, lesson=self.private_lesson)
        self.assertEqual(att.score, 2)

        # Incomplete structured answer misses keywords
        resp2 = self.client.post(
            reverse("quiz", args=[self.private_lesson.pk]),
            {
                str(self.mcq.pk): "A",
                str(self.structured.pk): "It supplies the thorax.",
            },
            follow=True,
        )
        self.assertContains(resp2, "1 of 2 correct")
        self.assertContains(resp2, "Needs more detail")

    def test_simulations_guest_student_and_privacy(self):
        sim = Simulation.objects.get(title="Acute Chest Pain & Cardiac Triage")
        # Guest plays public_sample simulation
        self.client.get(reverse("simulation_play", args=[sim.pk]))
        step1 = sim.steps.order_by("step_order").first()
        opt1 = step1.choices.get(is_optimal=True)
        self.client.post(
            reverse("simulation_play", args=[sim.pk]), {"choice_id": opt1.pk}
        )
        step2 = opt1.next_step
        opt2 = step2.choices.get(is_optimal=True)
        resp = self.client.post(
            reverse("simulation_play", args=[sim.pk]),
            {"choice_id": opt2.pk},
            follow=True,
        )
        self.assertContains(resp, "Scenario score: 4 of 4")

        # Private simulation blocks unenrolled user
        priv_sim = Simulation.objects.get(
            title="Distal Upper Limb & Hand Trauma Practical"
        )
        self.client.force_login(self.other_student)
        self.assertEqual(
            self.client.get(reverse("simulation_detail", args=[priv_sim.pk])).status_code,
            404,
        )

        # Enrolled student completes simulation and saves SimulationAttempt
        self.client.force_login(self.student)
        self.client.get(reverse("simulation_play", args=[sim.pk]))
        self.client.post(
            reverse("simulation_play", args=[sim.pk]), {"choice_id": opt1.pk}
        )
        resp = self.client.post(
            reverse("simulation_play", args=[sim.pk]),
            {"choice_id": opt2.pk},
            follow=True,
        )
        self.assertContains(resp, "Scenario score: 4 of 4")
        sa = SimulationAttempt.objects.get(student=self.student, simulation=sim)
        self.assertTrue(sa.completed)
        self.assertEqual(sa.score, 4)

        # Other student cannot view student's simulation attempt
        self.client.force_login(self.other_student)
        self.assertEqual(
            self.client.get(
                reverse("simulation_attempt_detail", args=[sa.pk])
            ).status_code,
            404,
        )

    def test_rag_assistant_safety_summarizer_and_question_generation(self):
        # Patient-specific prompt declined safely
        safety = answer_query(self.student, "I have chest pain, what dose should I take?")
        self.assertFalse(safety["sufficient"])
        self.assertIn("coursework only", safety["answer"])

        # Insufficient sources prompt
        insufficient = answer_query(self.student, "xyzzy quantum pharmacology protocol")
        self.assertFalse(insufficient["sufficient"])
        self.assertIn("instructor", insufficient["answer"])

        # Grounded RAG query retrieves enrolled private lesson
        grounded = answer_query(self.student, "When does coronary perfusion occur?")
        self.assertTrue(grounded["sufficient"])
        self.assertTrue(grounded["citations"])

        # Other student cannot retrieve private lesson via RAG
        other_rag = answer_query(
            self.other_student, "When does coronary perfusion occur?"
        )
        self.assertFalse(
            any("Coronary Perfusion" in c["title"] for c in other_rag["citations"])
        )

        # Summarizer & Question Generator
        summary = summarize_text(self.private_lesson.title, self.private_lesson.body, "heart")
        self.assertTrue(summary["bullets"])
        drafts = generate_practice_questions(
            self.private_lesson.title, self.private_lesson.body, "heart", count=2
        )
        self.assertTrue(drafts)

        # Student cannot save generated question into faculty lesson
        self.client.force_login(self.student)
        self.assertEqual(
            self.client.post(
                reverse("assistant_save_question"),
                {
                    "lesson_id": self.private_lesson.pk,
                    "objective": "Test",
                    "prompt": "Test?",
                    "option_a": "A",
                    "option_b": "B",
                    "option_c": "C",
                    "correct": "A",
                    "explanation": "Exp",
                },
            ).status_code,
            403,
        )

        # Faculty saves generated question into their own lesson
        self.client.force_login(self.faculty)
        self.client.post(
            reverse("assistant"),
            {"action": "ask", "prompt": "What does the left coronary artery supply?"},
        )
        self.assertTrue(
            TutorMessage.objects.filter(session__user=self.faculty).exists()
        )
        before_q = self.private_lesson.questions.count()
        self.client.post(
            reverse("assistant_save_question"),
            {
                "lesson_id": self.private_lesson.pk,
                "question_type": drafts[0]["question_type"],
                "objective": drafts[0]["objective"],
                "prompt": drafts[0]["prompt"],
                "option_a": drafts[0]["option_a"],
                "option_b": drafts[0]["option_b"],
                "option_c": drafts[0]["option_c"],
                "correct": drafts[0]["correct"],
                "expected_keywords": drafts[0]["expected_keywords"],
                "model_answer": drafts[0]["model_answer"],
                "explanation": drafts[0]["explanation"],
            },
        )
        self.assertEqual(self.private_lesson.questions.count(), before_q + 1)

    def test_faculty_analytics_and_pwa_offline_sync(self):
        # Record an attempt so analytics has real DB values
        Attempt.objects.create(
            student=self.student,
            lesson=self.private_lesson,
            score=1,
            answers=[
                {
                    "objective": "Identify coronary filling phase",
                    "passed": False,
                },
                {"objective": "Explain left coronary distribution", "passed": True},
            ],
        )
        self.client.force_login(self.faculty)
        analytics = self.client.get(reverse("faculty_analytics"))
        self.assertEqual(analytics.status_code, 200)
        self.assertContains(analytics, "Private Cardiology Seminar")
        self.assertContains(analytics, "Identify coronary filling phase")

        # PWA manifest, Service Worker, Offline page
        manifest = self.client.get(reverse("pwa_manifest"))
        self.assertEqual(manifest.status_code, 200)
        self.assertEqual(manifest.json()["short_name"], "MEDVED")

        sw = self.client.get(reverse("service_worker"))
        self.assertEqual(sw.status_code, 200)
        self.assertEqual(sw["Service-Worker-Allowed"], "/")
        self.assertIn(b"/dashboard/", sw.content)

        self.assertEqual(self.client.get(reverse("offline")).status_code, 200)

        # Offline sync endpoint updates enrolled student's LessonProgress & skips unenrolled
        self.client.force_login(self.student)
        other_lesson = Lesson.objects.filter(public_sample=True).first()
        sync_resp = self.client.post(
            reverse("api_offline_sync"),
            data=json.dumps(
                {
                    "items": [
                        {
                            "lesson_id": self.private_lesson.pk,
                            "completed": True,
                            "client_timestamp": timezone.now().isoformat(),
                        },
                        {
                            "lesson_id": other_lesson.pk,
                            "completed": True,
                            "client_timestamp": timezone.now().isoformat(),
                        },
                    ]
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(sync_resp.status_code, 200)
        body = sync_resp.json()
        self.assertEqual(len(body["synced"]), 1)
        self.assertEqual(body["synced"][0]["lesson_id"], self.private_lesson.pk)
        self.assertEqual(len(body["skipped"]), 1)
        self.assertTrue(
            LessonProgress.objects.get(
                student=self.student, lesson=self.private_lesson
            ).completed
        )
