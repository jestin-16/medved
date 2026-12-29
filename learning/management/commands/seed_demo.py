from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.models import Course, Lesson, Question


class Command(BaseCommand):
    help = "Create a public sample lesson and the Faculty permission group."

    @transaction.atomic
    def handle(self, **options):
        faculty, _ = Group.objects.get_or_create(name="Faculty")
        faculty.permissions.add(
            *Permission.objects.filter(
                content_type__app_label="learning",
                codename__in=[
                    "add_lesson",
                    "change_lesson",
                    "view_lesson",
                    "add_question",
                    "change_question",
                    "view_question",
                    "delete_question",
                ],
            )
        )
        if Lesson.objects.filter(public_sample=True).exists():
            self.stdout.write("A sample already exists.")
            return
        owner, _ = get_user_model().objects.get_or_create(
            username="sample-author", defaults={"is_active": False}
        )
        course, _ = Course.objects.get_or_create(
            title="Human anatomy", instructor=owner
        )
        lesson = Lesson.objects.create(
            course=course,
            title="Anatomical planes",
            published=True,
            public_sample=True,
            planes_diagram=True,
            source_url="https://openstax.org/books/anatomy-and-physiology-2e/pages/1-6-anatomical-terminology",
            body="An anatomical plane is an imaginary surface that divides the body. Select a plane to see which two regions it separates.",
        )
        for objective, prompt, key, explanation in [
            (
                "Recognise a transverse section",
                "Which plane separates the upper and lower parts of the body?",
                "C",
                "A transverse section cuts horizontally across the body.",
            ),
            (
                "Identify a sagittal view",
                "A diagram shows the body divided into left and right portions. Which plane is shown?",
                "A",
                "A sagittal plane runs from front to back, separating left from right.",
            ),
            (
                "Identify a frontal view",
                "Which plane divides the body into front and back portions?",
                "B",
                "The frontal plane, also called the coronal plane, separates the front from the back.",
            ),
        ]:
            Question.objects.create(
                lesson=lesson,
                objective=objective,
                prompt=prompt,
                option_a="Sagittal",
                option_b="Frontal",
                option_c="Transverse",
                correct=key,
                explanation=explanation,
            )
        self.stdout.write("Sample ready.")
