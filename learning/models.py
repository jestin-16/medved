from django.conf import settings
from django.db import models

from .atlas import TOPICS


DISCIPLINE_CHOICES = [
    ("medicine", "Medicine"),
    ("nursing", "Nursing"),
    ("allied_health", "Allied Health Sciences"),
    ("foundations", "Foundations & Interdisciplinary"),
]


class Course(models.Model):
    title = models.CharField(max_length=150)
    discipline = models.CharField(
        max_length=32, choices=DISCIPLINE_CHOICES, default="medicine"
    )
    subject = models.CharField(max_length=120, blank=True, default="Anatomy")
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
    sample_key = models.SlugField(max_length=80, unique=True, null=True, editable=False)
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
    TYPE_MCQ = "mcq"
    TYPE_STRUCTURED = "structured"
    TYPE_CHOICES = [
        (TYPE_MCQ, "Multiple choice"),
        (TYPE_STRUCTURED, "Structured short answer"),
    ]

    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="questions"
    )
    question_type = models.CharField(
        max_length=16, choices=TYPE_CHOICES, default=TYPE_MCQ
    )
    objective = models.CharField(max_length=120)
    prompt = models.TextField()
    option_a = models.CharField(max_length=200, blank=True)
    option_b = models.CharField(max_length=200, blank=True)
    option_c = models.CharField(max_length=200, blank=True)
    correct = models.CharField(
        max_length=1, choices=[(k, k) for k in "ABC"], blank=True
    )
    expected_keywords = models.TextField(
        blank=True,
        help_text="Comma-separated key concepts for evaluating structured answers.",
    )
    model_answer = models.TextField(
        blank=True,
        help_text="Reference answer shown after submission for structured questions.",
    )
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
    study_period = models.CharField(max_length=60, blank=True)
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
    client_updated_at = models.DateTimeField(null=True, blank=True)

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


class OfflineSyncEvent(models.Model):
    STATUS_SYNCED = "synced"
    STATUS_SKIPPED = "skipped"
    STATUS_CHOICES = [
        (STATUS_SYNCED, "Synced"),
        (STATUS_SKIPPED, "Skipped"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="offline_sync_events",
    )
    client_event_id = models.CharField(max_length=80)
    lesson = models.ForeignKey(
        Lesson,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="offline_sync_events",
    )
    completed = models.BooleanField(default=True)
    client_timestamp = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=24, choices=STATUS_CHOICES, default=STATUS_SYNCED
    )
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")
        constraints = (
            models.UniqueConstraint(
                fields=("user", "client_event_id"),
                name="unique_offline_event_per_user",
            ),
        )

    def __str__(self):
        return f"{self.user.username} · {self.client_event_id} ({self.status})"


class CourseResource(models.Model):
    KIND_NOTE = "study_note"
    KIND_DOCUMENT = "document"
    KIND_LINK = "reference_link"
    KIND_PROCEDURE = "procedure_guide"
    KIND_CHOICES = [
        (KIND_NOTE, "Study note"),
        (KIND_DOCUMENT, "Uploaded document"),
        (KIND_LINK, "Reference link"),
        (KIND_PROCEDURE, "Procedure guide"),
    ]

    VISIBILITY_ENROLLED = "enrolled"
    VISIBILITY_PUBLIC = "public"
    VISIBILITY_CHOICES = [
        (VISIBILITY_ENROLLED, "Enrolled students only"),
        (VISIBILITY_PUBLIC, "Publicly accessible"),
    ]

    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="resources"
    )
    lesson = models.ForeignKey(
        Lesson,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="resources",
    )
    atlas_topic = models.CharField(
        max_length=32, blank=True, choices=[(k, t["title"]) for k, t in TOPICS.items()]
    )
    title = models.CharField(max_length=160)
    resource_type = models.CharField(
        max_length=24, choices=KIND_CHOICES, default=KIND_NOTE
    )
    visibility = models.CharField(
        max_length=16,
        choices=VISIBILITY_CHOICES,
        default=VISIBILITY_ENROLLED,
        db_index=True,
        help_text="Public resources attached to a lesson stay private unless the lesson is published and marked as a public sample.",
    )
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    file = models.FileField(upload_to="course_resources/%Y/%m/", blank=True)
    external_url = models.URLField(blank=True)
    approved_for_ai = models.BooleanField(default=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="uploaded_resources",
    )
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")

    def clean(self):
        from django.core.exceptions import ValidationError

        errors = {}
        if self.lesson_id and self.course_id and self.lesson.course_id != self.course_id:
            errors["lesson"] = "Selected lesson must belong to the same course."
        if (
            self.visibility == self.VISIBILITY_PUBLIC
            and self.lesson_id
            and (not self.lesson.published or not self.lesson.public_sample)
        ):
            errors["visibility"] = (
                "Resources linked to unpublished or non-public-sample lessons cannot be public."
            )
        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return f"{self.course} · {self.title}"


class Simulation(models.Model):
    MODE_CASE = "case_study"
    MODE_PROCEDURE = "procedure"
    MODE_PRACTICAL = "practical_demo"
    MODE_CHOICES = [
        (MODE_CASE, "Case-based scenario"),
        (MODE_PROCEDURE, "Step-by-step procedure"),
        (MODE_PRACTICAL, "Virtual practical demonstration"),
    ]

    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="simulations"
    )
    title = models.CharField(max_length=160)
    discipline = models.CharField(
        max_length=32, choices=DISCIPLINE_CHOICES, default="medicine"
    )
    mode = models.CharField(max_length=24, choices=MODE_CHOICES, default=MODE_CASE)
    atlas_topic = models.CharField(
        max_length=32, blank=True, choices=[(k, t["title"]) for k, t in TOPICS.items()]
    )
    overview = models.TextField()
    patient_context = models.TextField(
        blank=True,
        help_text="Fictional educational context only; never enter real patient records.",
    )
    learning_objectives = models.TextField(blank=True)
    published = models.BooleanField(default=False)
    public_sample = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False, db_index=True)
    archived_at = models.DateTimeField(null=True, blank=True)
    archived_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="archived_simulations",
    )
    content_version = models.PositiveIntegerField(default=1)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("title", "pk")

    def __str__(self):
        return f"{self.course} · {self.title}"


class SimulationStep(models.Model):
    simulation = models.ForeignKey(
        Simulation, on_delete=models.CASCADE, related_name="steps"
    )
    step_order = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=150)
    prompt = models.TextField()
    clinical_vitals = models.JSONField(default=dict, blank=True)
    is_terminal = models.BooleanField(default=False)

    class Meta:
        ordering = ("step_order", "pk")

    def __str__(self):
        return f"{self.simulation.title} · Step {self.step_order}: {self.title}"


class SimulationChoice(models.Model):
    step = models.ForeignKey(
        SimulationStep, on_delete=models.CASCADE, related_name="choices"
    )
    label = models.CharField(max_length=220)
    next_step = models.ForeignKey(
        SimulationStep,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="incoming_choices",
    )
    is_optimal = models.BooleanField(default=False)
    points = models.PositiveSmallIntegerField(default=0)
    feedback = models.TextField()

    class Meta:
        ordering = ("pk",)

    def __str__(self):
        return self.label


class SimulationAttempt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="simulation_attempts",
    )
    simulation = models.ForeignKey(
        Simulation, on_delete=models.PROTECT, related_name="attempts"
    )
    simulation_title_snapshot = models.CharField(max_length=160, blank=True)
    content_version = models.PositiveIntegerField(default=1)
    current_step = models.ForeignKey(
        SimulationStep,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    history = models.JSONField(default=list)
    score = models.PositiveIntegerField(default=0)
    max_score = models.PositiveIntegerField(default=0)
    completed = models.BooleanField(default=False)
    is_abandoned = models.BooleanField(default=False, db_index=True)
    abandoned_at = models.DateTimeField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-pk",)


class TutorSession(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tutor_sessions",
    )
    course = models.ForeignKey(
        Course, null=True, blank=True, on_delete=models.SET_NULL
    )
    title = models.CharField(max_length=160, default="Study assistant")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-updated", "-pk")


class TutorMessage(models.Model):
    ROLE_USER = "user"
    ROLE_ASSISTANT = "assistant"
    ROLE_CHOICES = [(ROLE_USER, "User"), (ROLE_ASSISTANT, "Assistant")]

    session = models.ForeignKey(
        TutorSession, on_delete=models.CASCADE, related_name="messages"
    )
    role = models.CharField(max_length=16, choices=ROLE_CHOICES)
    content = models.TextField()
    citations = models.JSONField(default=list)
    engine = models.CharField(max_length=32, default="rag-local")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("pk",)


class CurriculumLink(models.Model):
    """One mapping to a catalogue key. Access always follows the original object."""

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        REVIEWED = "reviewed", "Reviewed"
        RETIRED = "retired", "Retired"
        SAMPLE = "sample", "Pilot sample"

    unit = models.CharField(max_length=100, db_index=True)
    lesson = models.ForeignKey(Lesson, null=True, on_delete=models.CASCADE)
    resource = models.ForeignKey(CourseResource, null=True, on_delete=models.CASCADE)
    simulation = models.ForeignKey(Simulation, null=True, on_delete=models.CASCADE)
    status = models.CharField(max_length=12, choices=Status, default=Status.DRAFT)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL
    )
    reviewed_at = models.DateTimeField(null=True)

    @property
    def target(self):
        return self.lesson or self.resource or self.simulation

    @property
    def available(self):
        if self.lesson_id:
            return self.lesson.published
        if self.simulation_id:
            return self.simulation.published and not self.simulation.is_archived
        return not self.resource.lesson_id or self.resource.lesson.published

    @property
    def kind(self):
        return "Lesson" if self.lesson_id else "Resource" if self.resource_id else "Simulation"

    class Meta:
        constraints = (
            models.CheckConstraint(
                condition=(
                    models.Q(lesson__isnull=False, resource__isnull=True, simulation__isnull=True)
                    | models.Q(lesson__isnull=True, resource__isnull=False, simulation__isnull=True)
                    | models.Q(lesson__isnull=True, resource__isnull=True, simulation__isnull=False)
                ),
                name="one_curriculum_target",
            ),
            *[
                models.UniqueConstraint(fields=["unit", kind], name=f"unit_unique_{kind}")
                for kind in ("lesson", "resource", "simulation")
            ],
        )
