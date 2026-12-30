"""Install the ANAT 105 samples without replacing existing content or reviews."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from learning.anatomy import BY_SAMPLE, STUDIES
from learning.models import Course, CurriculumLink, Lesson, Question


class Command(BaseCommand):
    help = "Install missing ANAT 105 study lessons and practice quizzes."

    def add_arguments(self, parser):
        parser.add_argument("--dry-run", action="store_true")

    @transaction.atomic
    def handle(self, **options):
        installed = Lesson.objects.filter(sample_key__in=BY_SAMPLE)
        keys = set(installed.values_list("sample_key", flat=True))
        missing = [study for study in STUDIES if study.key not in keys]
        if not missing:
            self.stdout.write(
                "All 10 samples installed. Existing content and reviews unchanged."
            )
            return
        # Continue the original pilot in its existing course. Never adopt a faculty course.
        courses = Course.objects.select_related("instructor")
        if keys:
            courses = courses.filter(pk__in=installed.values("course_id"))
        else:
            courses = courses.filter(
                title__in=[
                    "KUHS nursing pilot · Anatomy practice",
                    "Cardiopulmonary Nursing & Assessment",
                ]
            )
        course = courses.first()
        if course and (
            courses.count() != 1
            or course.instructor.username != "sample-author"
            or course.instructor.is_active
        ):
            raise CommandError(
                "Cannot identify a unique controlled nursing sample. No changes made."
            )
        users = get_user_model().objects
        if (
            not course
            and users.filter(username="sample-author", is_active=True).exists()
        ):
            raise CommandError("The sample author is active. No changes made.")
        if options["dry_run"]:
            self.stdout.write(
                f"Would add {len(missing)} lessons and {3 * len(missing)} questions. "
                + ("Reuse demo course." if course else "Create demo course.")
            )
            return
        if not course:
            owner, _ = users.get_or_create(
                username="sample-author", defaults={"is_active": False}
            )
            course = Course.objects.create(
                title="KUHS nursing pilot · Anatomy practice",
                instructor=owner,
                discipline="nursing",
                subject="Applied Anatomy",
                open_enrolment=True,
            )
        for study in missing:
            lesson = Lesson.objects.create(
                sample_key=study.key,
                course=course,
                title=study.title,
                published=True,
                public_sample=True,
                atlas_topic=study.image,
                body=study.body,
                source_url=study.source,
            )
            for objective, prompt, choices, key, explanation in study.questions:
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
                unit=study.unit_key, lesson=lesson, status=CurriculumLink.Status.SAMPLE
            )
        self.stdout.write(
            f"Added {len(missing)} lessons and {3 * len(missing)} questions. Faculty review pending."
        )
