"""Create a dedicated, opt-in practice course. Never open an existing course."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.atlas import TOPICS
from learning.models import Course, Lesson, Question

UNITS = {
    "heart": [
        (
            "Which chamber pumps blood into the systemic circulation?",
            ["Left ventricle", "Right ventricle", "Right atrium"],
            "A",
            "The left ventricle sends blood into the aorta.",
        ),
        (
            "Which vessel carries blood from the right ventricle?",
            ["Aorta", "Pulmonary trunk", "Superior vena cava"],
            "B",
            "The pulmonary trunk branches into arteries that carry blood toward the lungs.",
        ),
        (
            "Which cavity receives blood from the superior vena cava?",
            ["Left atrium", "Left ventricle", "Right atrium"],
            "C",
            "The superior vena cava returns blood from the upper body to the right atrium.",
        ),
    ],
    "skull": [
        (
            "Which bone forms the lower jaw?",
            ["Ethmoid", "Mandible", "Frontal bone"],
            "B",
            "The mandible is the movable bone of the lower jaw.",
        ),
        (
            "Which bone forms the forehead?",
            ["Frontal bone", "Mandible", "Occipital bone"],
            "A",
            "The frontal bone also forms part of the roof of each eye socket.",
        ),
        (
            "Where is the foramen magnum?",
            ["Mandible", "Nasal bone", "Occipital bone"],
            "C",
            "Look at the base of the skull to locate this opening in the occipital bone.",
        ),
    ],
    "hand": [
        (
            "How many metacarpals form one palm?",
            ["Four", "Five", "Eight"],
            "B",
            "Each digit has a corresponding metacarpal in the palm.",
        ),
        (
            "Which digit lacks a middle phalanx?",
            ["Index finger", "Little finger", "Thumb"],
            "C",
            "The thumb has a proximal and a distal phalanx.",
        ),
        (
            "Which phalanx is closest to the fingertip?",
            ["Distal", "Middle", "Proximal"],
            "A",
            "Distal means farther from the point of attachment of the limb.",
        ),
    ],
}


class Command(BaseCommand):
    help = "Create the optional 3D foundations course and nine graded questions."

    @transaction.atomic
    def handle(self, **options):
        title = "3D anatomy foundations"
        if Course.objects.filter(title=title).exists():
            self.stdout.write("Course already exists. No changes made.")
            return
        author, _ = get_user_model().objects.get_or_create(
            username="sample-author", defaults={"is_active": False}
        )
        course = Course.objects.create(
            title=title, instructor=author, open_enrolment=True
        )
        for key, rows in UNITS.items():
            t = TOPICS[key]
            lesson = Lesson.objects.create(
                course=course,
                title=t["title"],
                published=True,
                atlas_topic=key,
                source_url=t["source"],
                body=t["overview"]
                + "\n\n"
                + t["tip"]
                + "\n\nOpen the 3D view and try isolating each landmark. Use the linked reading to review its function, then return to take the quiz.",
            )
            for prompt, choices, correct, explanation in rows:
                Question.objects.create(
                    lesson=lesson,
                    objective=prompt,
                    prompt=prompt,
                    option_a=choices[0],
                    option_b=choices[1],
                    option_c=choices[2],
                    correct=correct,
                    explanation=explanation,
                )
        self.stdout.write("Created 3D anatomy foundations.")
