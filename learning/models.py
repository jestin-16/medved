from django.conf import settings
from django.db import models

from .atlas import TOPICS


class Course(models.Model):
    title = models.CharField(max_length=150)
    open_enrolment = models.BooleanField(
        default=False,
        help_text="Any signed-in student can join this course and access ALL its published lessons.",
    )
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="teaching"
    )
    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL, blank=True, related_name="courses"
    )

    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=150)
    body = models.TextField()
    atlas_topic = models.CharField(
        max_length=32, blank=True, choices=[(k, t["title"]) for k, t in TOPICS.items()]
    )
    published = models.BooleanField(default=False)
    public_sample = models.BooleanField(
        default=False,
        help_text="Anyone can read this lesson and try the quiz once published.",
    )
    source_url = models.URLField(blank=True)
    planes_diagram = models.BooleanField(
        default=False, help_text="Include the anatomical planes illustration."
    )

    def __str__(self):
        return f"{self.course} / {self.title}"


class Question(models.Model):
    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="questions"
    )
    objective = models.CharField(max_length=120)
    prompt = models.TextField()
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    correct = models.CharField(max_length=1, choices=[(k, k) for k in "ABC"])
    explanation = models.TextField()

    @property
    def options(self):
        return {"A": self.option_a, "B": self.option_b, "C": self.option_c}

    def __str__(self):
        return self.prompt


class Attempt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="attempts"
    )
    lesson = models.ForeignKey(
        Lesson, on_delete=models.PROTECT, related_name="attempts"
    )
    created = models.DateTimeField(auto_now_add=True)
    score = models.PositiveIntegerField()
    # Snapshot the grading details so editorial changes never alter past feedback.
    answers = models.JSONField()

    class Meta:
        ordering = ("-pk",)


class Bookmark(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookmarks"
    )
    key = models.CharField(max_length=40)

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=("student", "key"), name="one_bookmark_per_model"
            ),
        )


class PracticeRun(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="practice_runs"
    )
    created = models.DateTimeField(auto_now_add=True)
    answers = models.JSONField()
    score = models.PositiveSmallIntegerField()
