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


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    full_name = models.CharField(max_length=150, blank=True)
    institution = models.CharField(max_length=160, blank=True)
    department = models.CharField(max_length=160, blank=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name or self.user.username


class FacultyApplication(models.Model):
    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_DECLINED = "declined"
    STATUS_REVOKED = "revoked"
    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending review"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_DECLINED, "Declined"),
        (STATUS_REVOKED, "Revoked"),
    ]

    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="faculty_applications",
    )
    institution = models.CharField(max_length=160)
    department = models.CharField(max_length=160)
    rationale = models.TextField(blank=True)
    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default=STATUS_PENDING
    )
    created = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="reviewed_faculty_applications",
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    decision_note = models.TextField(blank=True)

    class Meta:
        ordering = ("-created", "-pk")
        constraints = (
            models.UniqueConstraint(
                fields=("applicant",),
                condition=models.Q(status="pending"),
                name="one_pending_faculty_application",
            ),
        )

    def __str__(self):
        return f"{self.applicant.username} ({self.get_status_display()})"


class RoleAuditEntry(models.Model):
    target = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="role_audit_entries",
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="performed_role_audits",
    )
    action = models.CharField(max_length=32)
    note = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")

    def __str__(self):
        return f"{self.target.username}: {self.action}"


class LessonProgress(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="lesson_progress",
    )
    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="progress_records"
    )
    last_viewed = models.DateTimeField(auto_now=True)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-last_viewed", "-pk")
        constraints = (
            models.UniqueConstraint(
                fields=("student", "lesson"),
                name="one_progress_per_student_lesson",
            ),
        )

    def __str__(self):
        state = "completed" if self.completed else "in progress"
        return f"{self.student.username} · {self.lesson.title} ({state})"
