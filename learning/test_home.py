from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .atlas import TOPICS
from .models import Course, Lesson, Simulation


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
        for key in ("heart", "brain", "skull"):
            self.assertContains(page, f"{reverse('atlas')}?model={key}")
        self.assertContains(page, reverse("signup"))
        self.assertContains(page, reverse("signup_faculty"))
        self.assertContains(page, reverse("practice"))

    def test_signed_in_visitor_can_resume_learning(self):
        user = get_user_model().objects.create_user(username="new-learner")
        self.client.force_login(user)
        page = self.client.get(reverse("home"))
        self.assertContains(page, 'href="{}">My dashboard'.format(reverse("dashboard")))
        self.assertContains(page, reverse("faculty_apply"))
        self.assertNotContains(page, 'class="join"')

    def test_guest_home_only_previews_published_public_samples(self):
        teacher = get_user_model().objects.create_user(username="teacher")
        course = Course.objects.create(title="3D anatomy foundations", instructor=teacher)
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

        with self.assertNumQueries(7):
            page = self.client.get(reverse("home"))
        self.assertEqual(page.context["sample"].title, "Public case")
        self.assertEqual(page.context["sample_simulation"].title, "Public case")
        self.assertNotContains(page, "Draft case")
        self.assertNotContains(page, "Private case")
