from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .atlas import TOPICS
from .models import Course, Lesson, Question, Simulation


class LandingTests(TestCase):
    def test_public_home_links_to_atlas_without_loading_a_model(self):
        page = self.client.get(reverse("home"))
        self.assertContains(page, "Human anatomy")
        self.assertContains(page, "Explore 3D atlas")
        self.assertContains(page, reverse("library"))
        self.assertNotContains(page, "<canvas")
        self.assertNotContains(page, "preview-manifest")
        self.assertNotContains(page, "posters/")
        self.assertEqual(page.context["topic_count"], len(TOPICS))
        for key in ("heart", "brain", "skull", "hand"):
            self.assertContains(page, f"{reverse('atlas')}?model={key}")
        self.assertContains(page, "No sign-in needed")
        self.assertContains(page, 'class="hv-prompt"', count=3)
        self.assertContains(page, "How to study with MEDVED")
        self.assertContains(page, reverse("signup"))
        self.assertContains(page, reverse("signup_faculty"))
        self.assertContains(page, reverse("login"))
        self.assertNotContains(page, 'id="primary-links"')
        self.assertNotContains(page, 'class="nav-toggle"')
        for name in ("practice", "simulations", "assistant"):
            self.assertNotContains(page, reverse(name))

    def test_full_navigation_is_available_inside_the_app(self):
        page = self.client.get(reverse("library"))
        self.assertContains(page, 'id="primary-links"')
        self.assertContains(page, 'class="nav-toggle"')
        for name in ("practice", "simulations", "assistant"):
            self.assertContains(page, reverse(name))

    def test_home_navigation_targets_home_sections(self):
        page = self.client.get(reverse("home"))
        for anchor in ("top", "models", "how-it-works", "faq"):
            self.assertContains(page, f'href="#{anchor}"', count=1)
            self.assertContains(page, f'id="{anchor}"', count=1)
        self.assertContains(page, "<summary>", count=4)

    def test_signed_in_visitor_can_resume_learning(self):
        user = get_user_model().objects.create_user(username="new-learner")
        self.client.force_login(user)
        page = self.client.get(reverse("home"))
        self.assertContains(page, 'href="{}">My dashboard'.format(reverse("dashboard")))
        self.assertContains(page, reverse("faculty_apply"))
        self.assertNotContains(page, "No sign-in needed")
        self.assertNotContains(page, 'class="join"')

    def test_home_does_not_fetch_or_embed_lesson_case_or_answer_data(self):
        teacher = get_user_model().objects.create_user(username="teacher")
        course = Course.objects.create(
            title="3D anatomy foundations", instructor=teacher
        )
        for title, published, public in (
            ("Draft case", False, True),
            ("Private case", True, False),
            ("Public case", True, True),
        ):
            for model in (Lesson, Simulation):
                model.objects.create(
                    course=course,
                    title=title,
                    published=published,
                    public_sample=public,
                )

        Question.objects.create(
            lesson=Lesson.objects.get(title="Public case"),
            prompt="Example question",
            option_a="First",
            option_b="Second",
            option_c="Third",
            correct="A",
            explanation="Example answer key",
        )
        with self.assertNumQueries(0):
            page = self.client.get(reverse("home"))
        for text in (
            "Draft case",
            "Private case",
            "Public case",
            course.title,
            "Example question",
            "Example answer key",
        ):
            self.assertNotContains(page, text)
        for key in ("sample_quiz", "sample_simulation", "sample", "platform_stats"):
            self.assertNotIn(key, page.context)
