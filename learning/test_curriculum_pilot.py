import csv
import hashlib
import json
from io import StringIO
from pathlib import Path

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase
from django.urls import reverse

from .curriculum import AIRWAY_SAMPLE, AIRWAY_UNIT, PERIODS
from .models import Attempt, Course, CourseResource, CurriculumLink, Lesson, Simulation
from .roles import ensure_faculty_group
from .views.curriculum import STRUCTURES


class PilotTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.student = users.create_user("learner")
        cls.owner = users.create_user("owner", is_staff=True)
        cls.other = users.create_user("other", is_staff=True)
        for teacher in (cls.owner, cls.other):
            teacher.groups.add(ensure_faculty_group())
        cls.course = Course.objects.create(title="Course", instructor=cls.owner)
        cls.lesson = Lesson.objects.create(
            title="Airways", course=cls.course, published=True, atlas_topic="lungs"
        )
        cls.coverage = reverse("curriculum_coverage")
        cls.study = reverse("kerala_map")

    def test_validated_study_preferences_are_independent_of_grades(self):
        self.assertEqual(len(PERIODS), 22)
        self.client.force_login(self.student)
        self.course.students.add(self.student)
        attempt = Attempt.objects.create(
            student=self.student, lesson=self.lesson, answers=[], score=0
        )

        def save(key):
            return self.client.post(
                reverse("account_profile"),
                {
                    "full_name": "Volunteer",
                    "email": "v@example.org",
                    "study_period": key,
                },
            )

        for key in [
            "nursing-2021-p01",
            "mbbs-2023-p03",
            "mlt-2024-p04",
            "bpt-2024-p05",
        ]:
            self.assertEqual(save(key).status_code, 302)
            selected = PERIODS[key]
            self.assertContains(
                self.client.get(reverse("student_dashboard")),
                reverse("kerala_stage", args=[selected.slug, selected.number]),
            )
        self.assertEqual(save("nursing-2023-p01").status_code, 200)
        self.assertEqual(self.student.profile.study_period, "bpt-2024-p05")
        self.assertEqual(save("").status_code, 302)
        self.assertEqual(self.student.courses.count(), 1)
        self.assertTrue(Attempt.objects.filter(pk=attempt.pk).exists())

    def test_coverage_and_review_scope(self):
        data = {
            "action": "add",
            "material": f"lesson-{self.lesson.pk}",
            "unit": AIRWAY_UNIT,
        }
        self.client.force_login(self.student)
        self.assertEqual(self.client.post(self.coverage, data).status_code, 403)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.coverage, data).status_code, 400)
        self.client.force_login(self.owner)
        self.assertEqual(
            self.client.post(self.coverage, {**data, "unit": "bogus"}).status_code, 400
        )
        for _ in range(2):
            self.assertEqual(self.client.post(self.coverage, data).status_code, 302)
        link = CurriculumLink.objects.get()
        self.assertEqual(link.status, "draft")
        self.assertContains(self.client.get(self.coverage), "Draft")
        self.assertNotContains(self.client.get(self.study), "Airways")
        action = {"action": "reviewed", "link": link.pk}
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.coverage, action).status_code, 404)
        self.client.force_login(self.owner)
        self.client.post(self.coverage, action)
        link.refresh_from_db()
        self.assertEqual(link.reviewed_by, self.owner)
        self.client.force_login(self.student)
        self.assertNotContains(self.client.get(self.study), "Airways")
        self.course.students.add(self.student)
        self.assertContains(self.client.get(self.study), "Airways", count=1)
        self.client.force_login(self.owner)
        self.client.post(self.coverage, {"link": link.pk, "action": "retired"})
        self.assertNotContains(self.client.get(self.study), "Airways")
        self.assertTrue(self.lesson.published)

    def test_reuse_and_visibility(self):
        self.client.force_login(self.student)
        resource = CourseResource.objects.create(
            course=self.course,
            lesson=self.lesson,
            title="Private handout",
            content="Enrolled note",
        )
        sim = Simulation.objects.create(
            course=self.course, title="Chest case", published=True
        )
        for key in [AIRWAY_UNIT, "mbbs-2023-p01-anatomy"]:
            CurriculumLink.objects.create(
                unit=key, resource=resource, status="reviewed"
            )
            CurriculumLink.objects.create(unit=key, simulation=sim, status="reviewed")
        for title in ["Enrolled note", "Chest case"]:
            self.assertNotContains(self.client.get(self.study), title)
        self.course.students.add(self.student)
        for url in [self.study, reverse("kerala_stage", args=["mbbs", 1])]:
            self.assertContains(self.client.get(url), "Enrolled note")
            self.assertContains(self.client.get(url), "Chest case")
        sim.is_archived = True
        sim.save()
        self.lesson.published = False
        self.lesson.save()
        for title in ["Enrolled note", "Chest case"]:
            self.assertNotContains(self.client.get(self.study), title)

    def test_import_retries_and_reporting(self):
        call_command("seed_kerala", dry_run=True, stdout=StringIO())
        self.assertFalse(Lesson.objects.filter(sample_key=AIRWAY_SAMPLE).exists())
        call_command("seed_kerala", stdout=StringIO())
        sample = Lesson.objects.get(sample_key=AIRWAY_SAMPLE)
        sample.title = "Edited practice"
        sample.save()
        self.assertContains(self.client.get(self.study), "Edited practice")
        self.assertContains(
            self.client.get(reverse("lesson", args=[sample.pk])), "FMA7396"
        )
        self.assertEqual(sample.questions.count(), 3)
        url = reverse("quiz", args=[sample.pk])
        answers = {str(q.pk): q.correct for q in sample.questions.all()}
        self.assertContains(self.client.post(url, answers), "3 of 3")
        self.assertEqual(Attempt.objects.count(), 0)
        self.client.force_login(self.student)
        sample.course.students.add(self.student)
        for first_score in [False, True]:
            data = answers.copy()
            if not first_score:
                data[str(sample.questions.order_by("pk").first().pk)] = "B"
            self.client.post(url, data)
        sample.course.instructor = self.owner
        sample.course.save()
        CurriculumLink.objects.update(status="retired")
        call_command("seed_kerala", stdout=StringIO())
        self.assertEqual(CurriculumLink.objects.get().status, "retired")
        self.assertEqual(
            Lesson.objects.get(sample_key=AIRWAY_SAMPLE).title, "Edited practice"
        )
        self.assertEqual(
            list(sample.attempts.order_by("pk").values_list("score", flat=True)), [2, 3]
        )
        self.client.force_login(self.owner)
        self.assertContains(
            self.client.get(reverse("report", args=[sample.pk])),
            "Trace air through the conducting zone",
        )

    def test_import_refuses_faculty_course(self):
        self.course.title = "Cardiopulmonary Nursing & Assessment"
        self.course.save()
        with self.assertRaises(CommandError):
            call_command("seed_kerala")
        self.assertEqual(self.course.lessons.count(), 1)

    def test_draft_notes_are_server_side(self):
        url = reverse("organ_study")
        self.assertNotContains(self.client.get(url), "endometrium")
        self.client.force_login(self.student)
        self.assertNotContains(self.client.get(url), "endometrium")
        self.client.force_login(self.owner)
        self.assertContains(self.client.get(url), "endometrium")
        self.assertContains(self.client.get(url), "data-note=", count=3)

    def test_hra_crosswalk_and_geometry(self):
        folder = Path(__file__).parent / "static/learning/models/hra"
        raw = (folder / "VH_F_Uterus.glb").read_bytes()
        self.assertEqual(
            hashlib.sha256(raw).hexdigest(),
            "a484956788ecc2ab05ca7720d9b33d265677e238f144cc28481aad2f7a0c9a95",
        )
        self.assertEqual(
            hashlib.sha256((folder / "crosswalk.csv").read_bytes()).hexdigest(),
            "d30bd7a11810bdc964543dfd675ad859b81f8f36997efeff95f48d48a5050b06",
        )
        nodes = json.loads(raw[20 : 20 + int.from_bytes(raw[12:16], "little")])["nodes"]
        meshes = {
            node["name"]: node["extras"]["ontologyid"]
            for node in nodes
            if "mesh" in node
        }
        with (folder / "crosswalk.csv").open() as f:
            mapping = {row["node_name"]: row["OntologyID"] for row in csv.DictReader(f)}
        self.assertEqual(set(meshes) - set(mapping), {"VH_F_cornua"})
        for _, key, identifier in STRUCTURES:
            self.assertEqual(mapping[key], identifier)
            self.assertEqual(meshes[key], identifier)
