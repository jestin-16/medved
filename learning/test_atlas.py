import gzip
import json
import re
from pathlib import Path

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .atlas import TOPICS
from .models import Bookmark, Course, PracticeRun


class AtlasFiles(SimpleTestCase):
    def test_viewers_import_the_same_versioned_chunk(self):
        directory = Path(__file__).parent / "static/learning"
        chunks = set()
        for name in ("atlas", "organ", "specimen"):
            source = (directory / f"{name}.bundle.js").read_text()
            imports = re.findall(r'"\./(viewer\.shared-[A-Z0-9]+\.js)"', source)
            self.assertEqual(len(imports), 1, name)
            chunks.update(imports)
        self.assertEqual(len(chunks), 1)
        chunk = directory / chunks.pop()
        self.assertTrue(chunk.is_file())
        self.assertTrue(chunk.with_suffix(".js.LEGAL.txt").is_file())

    def test_complete_model_pack(self):
        base = Path(__file__).parent / "static/learning"
        directory = base / "models"
        data = json.loads((directory / "atlas.json").read_text())
        parts = data["parts"]
        self.assertEqual(len(parts), 2234)
        self.assertEqual(len(data["concepts"]), 3432)
        self.assertEqual(len({p[1] for p in parts.values()}), 15)
        self.assertEqual(set(TOPICS), data["studies"].keys())
        for key, ids in data["studies"].items():
            self.assertTrue(ids and set(ids) <= parts.keys())
            self.assertTrue((base / "thumbs" / f"{key}.webp").is_file())
            self.assertEqual(
                (directory / f"{key}.ao").stat().st_size,
                sum(parts[i][4] for i in ids if parts[i][2] == key),
            )
        for c in data["concepts"].values():
            self.assertTrue(c["elements"] and set(c["elements"]) <= parts.keys())
        sizes = {}
        for _, _, packet, start, nv, ni, _ in parts.values():
            if packet not in sizes:
                sizes[packet] = len(
                    gzip.decompress((directory / f"{packet}.bin.gz").read_bytes())
                )
            self.assertEqual(ni % 3, 0)
            self.assertLessEqual(
                start + ((nv * 18 + 3) // 4) * 4 + ni * 4, sizes[packet]
            )


class AtlasTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.student = get_user_model().objects.create_user("learner")
        cls.other = get_user_model().objects.create_user("other")
        call_command("seed_atlas")

    def test_homepage_and_atlas_redirect(self):
        home_resp = self.client.get("/")
        self.assertEqual(home_resp.status_code, 200)
        self.assertContains(home_resp, "Explore anatomy in 3D")
        self.assertNotContains(home_resp, "3D anatomy foundations")
        self.assertContains(self.client.get(reverse("library")), "3D anatomy foundations")
        self.assertNotContains(home_resp, "atlas.bundle.js")

        redir = self.client.get("/?model=heart")
        self.assertRedirects(redir, "/atlas/?model=heart")

        atlas_resp = self.client.get("/atlas/")
        self.assertEqual(atlas_resp.status_code, 200)
        self.assertContains(atlas_resp, "atlas.bundle.js")

    def test_registration_with_guest_bookmark(self):
        self.client.post("/bookmarks/", {"key": "brain", "save": "1"})
        password = "Example-museum-3044"
        response = self.client.post(
            "/signup/",
            {"username": "new_user", "password1": password, "password2": password},
            follow=True,
        )
        self.assertRedirects(response, reverse("student_dashboard"))
        learner = get_user_model().objects.get(username="new_user")
        self.assertFalse(learner.is_staff)
        self.assertEqual(learner.bookmarks.get().key, "brain")

    def test_bookmark_scope_and_validation(self):
        self.client.force_login(self.student)
        for key in ("heart", "FJ2428", "FMA7088", "body", "cardiac"):
            for _ in range(2):
                self.assertEqual(
                    self.client.post(
                        "/bookmarks/", {"key": key, "save": "1"}
                    ).status_code,
                    200,
                )
        self.assertEqual(Bookmark.objects.count(), 5)
        self.assertEqual(
            self.client.post(
                "/bookmarks/", {"key": "unknown", "save": "1"}
            ).status_code,
            400,
        )
        self.client.post("/bookmarks/", {"key": "body", "save": "0"})
        self.assertEqual(Bookmark.objects.count(), 4)
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse("atlas")).context["saved"], [])

    def test_closed_course_stays_private(self):
        self.client.force_login(self.student)
        course = Course.objects.create(title="Private", instructor=self.other)
        path = reverse("enrol", args=[course.pk])
        self.assertEqual(self.client.post(path).status_code, 404)
        self.assertFalse(course.students.exists())

    def test_join_and_open_3d_lesson(self):
        call_command("seed_atlas")
        course = Course.objects.get()
        self.client.force_login(self.student)
        self.assertContains(self.client.get("/library/"), "Join course")
        lesson = course.lessons.get(atlas_topic="heart")
        url = reverse("lesson", args=[lesson.pk])
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertRedirects(
            self.client.post(reverse("enrol", args=[course.pk])), "/courses/"
        )
        self.assertContains(self.client.get(url), "?model=heart")
        self.assertEqual(lesson.questions.count(), 3)

    def test_practice_has_a_preview_before_javascript_and_retry_keeps_question(self):
        page = self.client.get(reverse("practice"))
        game = self.client.session["practice"]
        key = game["questions"][0]["answer"]
        self.assertContains(page, f'thumbs/{key}.webp')
        self.assertContains(page, 'alt="Anatomy model to identify"')
        self.assertContains(page, 'href="/practice/">Retry 3D')
        self.assertNotContains(page, "Preparing model")
        self.client.get(reverse("practice"))
        self.assertEqual(self.client.session["practice"], game)

    def test_practice_rejects_invalid_choice(self):
        self.client.get("/practice/")
        game = self.client.session["practice"]
        self.assertEqual(
            self.client.post(
                "/practice/", {"token": game["id"], "index": 0, "choice": "invalid"}
            ).status_code,
            400,
        )
        self.assertEqual(self.client.session["practice"]["answers"], [])

    def test_practice_replay_and_privacy(self):
        self.client.force_login(self.student)
        self.client.get("/practice/")
        game = self.client.session["practice"]
        for i, q in enumerate(game["questions"]):
            post = {"token": game["id"], "index": i, "choice": q["answer"]}
            self.client.post("/practice/", post)
            self.client.post("/practice/", post)
        self.assertContains(self.client.get("/practice/"), "5 of 5 correct")
        self.assertEqual(PracticeRun.objects.get().score, 5)
        self.assertContains(self.client.get("/courses/"), "5/5")
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get("/courses/"), "5/5")
