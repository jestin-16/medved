"""Install the opt-in airway sample without rewriting faculty material."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.curriculum import AIRWAY_SAMPLE, AIRWAY_UNIT
from learning.models import Course, CurriculumLink, Lesson, Question

QUESTIONS = (
    (
        "Trace air through the conducting zone",
        "Which structure leads directly into the two main bronchi?",
        ("Trachea", "Left main bronchus", "Oesophagus"),
        "A",
        "The trachea is the common passage just before the airway divides into right and left main bronchi.",
    ),
    (
        "Locate the carina",
        "Where would you look for the carina?",
        (
            "At the top of the larynx",
            "At the first division of the trachea",
            "Inside an alveolus",
        ),
        "B",
        "The carina is the ridge at the tracheal division. Find the first fork before following smaller branches.",
    ),
    (
        "Compare the main bronchi",
        "Which path usually continues more directly downwards from the adult trachea?",
        ("Left main bronchus", "Both at the same angle", "Right main bronchus"),
        "C",
        "The right main bronchus usually runs more vertically. Judge the angle from the trachea in a front view.",
    ),
)


class Command(BaseCommand):
    help = "Add the KUHS ANAT 105 airway practice sample to a controlled demo course."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true")

    @transaction.atomic
    def handle(self, **options):
        if Lesson.objects.filter(sample_key=AIRWAY_SAMPLE).exists():
            self.stdout.write(
                "Airway sample already installed. Existing content and reviews unchanged."
            )
            return
        title = "Cardiopulmonary Nursing & Assessment"
        courses = Course.objects.select_related("instructor").filter(title=title)
        course = courses.first()
        if course and (
            courses.count() != 1
            or course.instructor.username != "sample-author"
            or course.instructor.is_active
        ):
            raise CommandError(
                "Cannot identify a unique controlled nursing sample. No changes made."
            )
        if (
            not course
            and get_user_model()
            .objects.filter(username="sample-author", is_active=True)
            .exists()
        ):
            raise CommandError("The sample author is active. No changes made.")
        if options["dry_run"]:
            self.stdout.write(
                "Would add 1 airway sample, 3 questions and 1 pilot link. "
                + ("Reuse demo course." if course else "Create demo course.")
            )
            return
        if not course:
            owner, _ = get_user_model().objects.get_or_create(
                username="sample-author", defaults={"is_active": False}
            )
            course = Course.objects.create(
                title="KUHS nursing pilot · Anatomy practice",
                instructor=owner,
                discipline="nursing",
                subject="Cardiopulmonary Care",
                open_enrolment=True,
            )
        lesson = Lesson.objects.create(
            sample_key=AIRWAY_SAMPLE,
            course=course,
            title="Follow the airway to its first fork",
            published=True,
            public_sample=True,
            atlas_topic="lungs",
            body=(
                "Start below the larynx. The trachea carries air through the neck into the chest. Its lower end divides into the right and left main bronchi. The ridge inside that fork is the carina.\n\n"
                "Each main bronchus leads to one lung. In adults the right branch usually runs more vertically and is shorter and wider than the left. Compare both with the centre line of the trachea. In a front view the person’s right is on your left."
            ),
            source_url="https://www.ncbi.nlm.nih.gov/books/NBK556044/",
        )
        for objective, prompt, choices, key, explanation in QUESTIONS:
            Question.objects.create(
                lesson=lesson,
                objective=objective,
                prompt=prompt,
                option_a=choices[0],
                option_b=choices[1],
                option_c=choices[2],
                correct=key,
                explanation=explanation,
            )
        CurriculumLink.objects.create(
            unit=AIRWAY_UNIT, lesson=lesson, status=CurriculumLink.Status.SAMPLE
        )
        self.stdout.write(
            f"Created practice sample /lessons/{lesson.pk}/ and 3 questions. Faculty review pending."
        )
