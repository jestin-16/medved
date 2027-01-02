from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, URLValidator
from django.db import models, router, transaction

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
    TYPE_HOTSPOT = "hotspot"
    TYPE_CHOICES = [
        (TYPE_MCQ, "Multiple choice"),
        (TYPE_STRUCTURED, "Structured short answer"),
        (TYPE_HOTSPOT, "Image hotspot identification"),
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
    option_d = models.CharField(max_length=200, blank=True)
    option_e = models.CharField(max_length=200, blank=True)
    correct = models.CharField(
        max_length=1, choices=[(k, k) for k in "ABCDE"], blank=True
    )
    expected_keywords = models.TextField(
        blank=True,
        help_text="Comma-separated key concepts for evaluating structured answers.",
    )
    model_answer = models.TextField(
        blank=True,
        help_text="Reference answer shown after submission for structured questions.",
    )
    image = models.FileField(
        upload_to="question_images/%Y/%m/",
        blank=True,
        help_text="Optional raster illustration (PNG, JPEG, or WebP, max 5 MiB).",
    )
    image_alt = models.CharField(
        max_length=240,
        blank=True,
        help_text="Accessible description of the image without revealing the answer.",
    )
    hotspot_json = models.JSONField(default=dict, blank=True)
    rubric_json = models.JSONField(default=dict, blank=True)
    competencies = models.ManyToManyField(
        "Competency", blank=True, related_name="questions"
    )
    version = models.PositiveIntegerField(default=1)
    explanation = models.TextField()

    @property
    def options(self):
        opts = {"A": self.option_a, "B": self.option_b, "C": self.option_c}
        if (self.option_d or "").strip():
            opts["D"] = self.option_d
        if (self.option_e or "").strip():
            opts["E"] = self.option_e
        return opts

    def clean(self):
        errors = {}
        if self.question_type == self.TYPE_MCQ:
            a = (self.option_a or "").strip()
            b = (self.option_b or "").strip()
            c = (self.option_c or "").strip()
            d = (self.option_d or "").strip()
            e = (self.option_e or "").strip()
            for fname, val in (("option_a", a), ("option_b", b), ("option_c", c)):
                if not val:
                    errors[fname] = "Options A, B, and C are required for multiple-choice questions."
            if e and not d:
                errors["option_d"] = "Fill option D before adding option E."
            valid_letters = {"A", "B", "C"}
            if d:
                valid_letters.add("D")
            if d and e:
                valid_letters.add("E")
            if not self.correct:
                errors["correct"] = "Select the correct option."
            elif self.correct not in valid_letters:
                errors["correct"] = f"Correct option must be one of: {', '.join(sorted(valid_letters))}."
        elif self.question_type == self.TYPE_STRUCTURED:
            if not (self.expected_keywords or "").strip():
                errors["expected_keywords"] = "Enter comma-separated key concepts."
            if not (self.model_answer or "").strip():
                errors["model_answer"] = "Provide a reference model answer."
        elif self.question_type == self.TYPE_HOTSPOT:
            if not self.image:
                errors["image"] = "An uploaded illustration is required for hotspot questions."
            if not (self.image_alt or "").strip():
                errors["image_alt"] = "Provide an accessible description that does not reveal the answer."
            hs = self.hotspot_json or {}
            spots = hs.get("spots") if isinstance(hs, dict) else None
            target_id = hs.get("target_id") if isinstance(hs, dict) else None
            if not isinstance(spots, list) or len(spots) < 2:
                errors["hotspot_json"] = "Hotspot JSON must define at least 2 spots."
            else:
                ids = set()
                for s in spots:
                    if not isinstance(s, dict) or not str(s.get("id", "")).strip():
                        errors["hotspot_json"] = "Each hotspot must include a non-empty id."
                        break
                    sid = str(s["id"]).strip()
                    if sid in ids:
                        errors["hotspot_json"] = f"Duplicate hotspot id '{sid}'."
                        break
                    ids.add(sid)
                    try:
                        x = float(s.get("x"))
                        y = float(s.get("y"))
                    except (TypeError, ValueError):
                        errors["hotspot_json"] = "Hotspot x and y must be numbers between 0 and 100."
                        break
                    if not (0.0 <= x <= 100.0 and 0.0 <= y <= 100.0):
                        errors["hotspot_json"] = "Hotspot x and y must be between 0 and 100."
                        break
                if "hotspot_json" not in errors and str(target_id or "").strip() not in ids:
                    errors["hotspot_json"] = "target_id must match one of the defined hotspot ids."
        if self.image and not (self.image_alt or "").strip() and "image_alt" not in errors:
            errors["image_alt"] = "Provide an accessible description for the attached image."
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        watched = {
            "question_type", "objective", "prompt",
            "option_a", "option_b", "option_c", "option_d", "option_e",
            "correct", "expected_keywords", "model_answer",
            "image", "image_alt", "hotspot_json", "rubric_json", "explanation",
        }
        if not is_insert and (uf_set is None or bool(uf_set & watched)):
            db_alias = _write_db_alias(self, kwargs)
            cur_ver = (
                Question.objects.using(db_alias)
                .filter(pk=self.pk)
                .values_list("version", flat=True)
                .first()
            )
            self.version = (cur_ver or self.version or 1) + 1
            if preserved_uf is not None and "version" not in uf_set:
                kwargs["update_fields"] = (*preserved_uf, "version")
        elif preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf
        super().save(*args, **kwargs)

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
    curriculum_edition = models.ForeignKey(
        "CurriculumEdition",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="user_profiles",
    )
    current_phase = models.ForeignKey(
        "ProfessionalPhase",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="user_profiles",
    )
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    full_name = models.CharField(max_length=150, blank=True)
    institution = models.CharField(max_length=160, blank=True)
    department = models.CharField(max_length=160, blank=True)
    updated = models.DateTimeField(auto_now=True)

    def _validate_curriculum_preference(self, edition_id, phase_id, *, using=None, lock=False):
        if not phase_id:
            return
        if not edition_id:
            raise ValidationError(
                {
                    "current_phase": (
                        "Select a curriculum edition when choosing a professional phase."
                    )
                }
            )
        pqs = ProfessionalPhase.objects.all()
        if using:
            pqs = pqs.using(using)
        if lock:
            pqs = pqs.select_for_update()
        phase_edition_id = (
            pqs.filter(pk=phase_id).values_list("edition_id", flat=True).first()
        )
        if phase_edition_id is not None and phase_edition_id != edition_id:
            raise ValidationError(
                {
                    "current_phase": (
                        "Selected phase must belong to the selected curriculum edition."
                    )
                }
            )

    def clean(self):
        self._validate_curriculum_preference(
            self.curriculum_edition_id, self.current_phase_id, using=self._state.db
        )

    def save(self, *args, **kwargs):
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        updating_edition = _updating_fk(uf_set, "curriculum_edition")
        updating_phase = _updating_fk(uf_set, "current_phase")

        if not is_insert and not updating_edition and not updating_phase:
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            if is_insert or (updating_edition and updating_phase):
                eff_ed = self.curriculum_edition_id
                eff_ph = self.current_phase_id
            else:
                persisted = (
                    UserProfile.objects.using(db_alias)
                    .select_for_update()
                    .filter(pk=self.pk)
                    .values_list("curriculum_edition_id", "current_phase_id")
                    .first()
                )
                if persisted is None:
                    eff_ed = self.curriculum_edition_id
                    eff_ph = self.current_phase_id
                else:
                    p_ed, p_ph = persisted
                    eff_ed = self.curriculum_edition_id if updating_edition else p_ed
                    eff_ph = self.current_phase_id if updating_phase else p_ph
            self._validate_curriculum_preference(eff_ed, eff_ph, using=db_alias, lock=True)
            super().save(*args, **kwargs)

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
    competencies = models.ManyToManyField("Competency", blank=True, related_name="simulations")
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


CHART_SECTIONS = ("history", "exam", "labs", "imaging")
validate_simulation_media = URLValidator(schemes=["https"])


def validate_chart_tabs(value):
    if not isinstance(value, dict) or any(
        key not in CHART_SECTIONS or not isinstance(text, str) or not text.strip()
        or len(text) > 3000 for key, text in value.items()
    ):
        raise ValidationError("Use history, exam, labs or imaging with 1–3000 characters each.")


class SimulationStep(models.Model):
    simulation = models.ForeignKey(
        Simulation, on_delete=models.CASCADE, related_name="steps"
    )
    step_order = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=150)
    prompt = models.TextField()
    clinical_vitals = models.JSONField(default=dict, blank=True)
    is_terminal = models.BooleanField(default=False)
    chart_tabs = models.JSONField(default=dict, blank=True, validators=[validate_chart_tabs])
    media_url = models.URLField(max_length=500, blank=True, validators=[validate_simulation_media])

    @property
    def chart_panels(self):
        try:
            validate_chart_tabs(self.chart_tabs)
        except ValidationError:
            return []
        return [(key, self.chart_tabs[key]) for key in CHART_SECTIONS if key in self.chart_tabs]

    @property
    def safe_media_url(self):
        if self.media_url:
            try:
                validate_simulation_media(self.media_url)
            except ValidationError:
                return ""
        return self.media_url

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
    competency = models.ForeignKey(
        "Competency",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="curriculum_links",
    )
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
            *[
                models.UniqueConstraint(
                    fields=["competency", kind],
                    condition=models.Q(competency__isnull=False),
                    name=f"competency_unique_{kind}",
                )
                for kind in ("lesson", "resource", "simulation")
            ],
        )

    def clean(self):
        _validate_curriculum_link_competency(
            self.unit, self.competency_id, using=self._state.db
        )

    def save(self, *args, **kwargs):
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        updating_unit = uf_set is None or "unit" in uf_set
        updating_comp = _updating_fk(uf_set, "competency")

        if not is_insert and not updating_unit and not updating_comp:
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            if is_insert or (updating_unit and updating_comp):
                effective_unit = self.unit
                effective_comp_id = self.competency_id
            else:
                persisted = (
                    CurriculumLink.objects.using(db_alias)
                    .select_for_update()
                    .filter(pk=self.pk)
                    .values_list("unit", "competency_id")
                    .first()
                )
                if persisted is None:
                    effective_unit = self.unit
                    effective_comp_id = self.competency_id
                else:
                    p_unit, p_comp_id = persisted
                    effective_unit = self.unit if updating_unit else p_unit
                    effective_comp_id = (
                        self.competency_id if updating_comp else p_comp_id
                    )
            _validate_curriculum_link_competency(
                effective_unit, effective_comp_id, using=db_alias, lock=True
            )
            super().save(*args, **kwargs)


SHA256_VALIDATOR = RegexValidator(
    regex=r"^[0-9a-fA-F]{64}$",
    message="Must be a 64-character hexadecimal SHA-256 digest.",
)


def _normalize_update_fields(update_fields):
    """Return (preserved_iterable, frozenset_of_names) or (None, None)."""
    if update_fields is None:
        return None, None
    preserved = tuple(update_fields)
    return preserved, frozenset(preserved)


def _updating_fk(update_fields_set, field_name):
    """Return True if full save or field_name / field_name_id is being updated."""
    if update_fields_set is None:
        return True
    return field_name in update_fields_set or f"{field_name}_id" in update_fields_set


def _write_db_alias(instance, kwargs):
    return (
        kwargs.get("using")
        or instance._state.db
        or router.db_for_write(type(instance), instance=instance)
    )


def _validate_phase_matches_edition(edition_id, phase_id, *, using=None, lock=False):
    if not phase_id or not edition_id:
        return
    qs = ProfessionalPhase.objects.all()
    if using:
        qs = qs.using(using)
    if lock:
        qs = qs.select_for_update()
    phase_edition_id = qs.filter(pk=phase_id).values_list("edition_id", flat=True).first()
    if phase_edition_id is not None and phase_edition_id != edition_id:
        raise ValidationError(
            {"phase": "Selected phase must belong to the same curriculum edition."}
        )


def _validate_competency_ownership(
    edition_id, subject_id, topic_id, *, using=None, lock=False
):
    """Validate edition -> subject -> topic ownership using authoritative DB rows."""
    errors = {}
    if subject_id and edition_id:
        sqs = Subject.objects.all()
        if using:
            sqs = sqs.using(using)
        if lock:
            sqs = sqs.select_for_update()
        subject_edition_id = (
            sqs.filter(pk=subject_id).values_list("edition_id", flat=True).first()
        )
        if subject_edition_id is not None and subject_edition_id != edition_id:
            errors["subject"] = (
                "Selected subject must belong to the same curriculum edition."
            )
    if topic_id and subject_id:
        tqs = Topic.objects.all()
        if using:
            tqs = tqs.using(using)
        if lock:
            tqs = tqs.select_for_update()
        topic_subject_id = (
            tqs.filter(pk=topic_id).values_list("subject_id", flat=True).first()
        )
        if topic_subject_id is not None and topic_subject_id != subject_id:
            errors["topic"] = "Selected topic must belong to the selected subject."
    if errors:
        raise ValidationError(errors)


def _validate_integration_ownership(
    host_subject_id, competency_id, *, using=None, lock=False
):
    """Validate integration links stay within one edition and are cross-subject."""
    if not host_subject_id or not competency_id:
        return
    sqs = Subject.objects.all()
    cqs = Competency.objects.all()
    if using:
        sqs = sqs.using(using)
        cqs = cqs.using(using)
    if lock:
        sqs = sqs.select_for_update()
        cqs = cqs.select_for_update()
    host_edition_id = (
        sqs.filter(pk=host_subject_id).values_list("edition_id", flat=True).first()
    )
    comp_row = (
        cqs.filter(pk=competency_id).values_list("edition_id", "subject_id").first()
    )
    if host_edition_id is None or comp_row is None:
        return
    comp_edition_id, comp_subject_id = comp_row
    if host_edition_id != comp_edition_id:
        raise ValidationError(
            {
                "host_subject": (
                    "Hosting subject and competency must belong to the same "
                    "curriculum edition."
                )
            }
        )
    if host_subject_id == comp_subject_id:
        raise ValidationError(
            {
                "host_subject": (
                    "Cannot create a cross-subject integration link to a "
                    "competency's own owning subject."
                )
            }
        )


def _validate_curriculum_link_competency(unit, competency_id, *, using=None, lock=False):
    """Ensure CurriculumLink.unit matches '<edition.slug>:<competency.code>' when linked."""
    if not competency_id:
        return
    cqs = Competency.objects.all()
    if using:
        cqs = cqs.using(using)
    if lock:
        cqs = cqs.select_for_update()
    row = cqs.filter(pk=competency_id).values_list("edition__slug", "code").first()
    if row is None:
        return
    edition_slug, code = row
    expected = f"{edition_slug}:{code}"
    if unit != expected:
        raise ValidationError(
            {
                "unit": (
                    f"Unit key must match the competency's edition-scoped key "
                    f"('{expected}')."
                )
            }
        )


class Programme(models.Model):
    """Academic programme supported by MEDVED (e.g. mbbs, nursing, bpt, mlt)."""

    slug = models.SlugField(max_length=40, unique=True)
    name = models.CharField(max_length=120)
    short_name = models.CharField(max_length=40)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("name", "pk")

    def __str__(self):
        return self.name


class CurriculumEdition(models.Model):
    """Immutable regulatory or syllabus edition under a Programme.

    `slug` is globally unique (e.g. cbme-2018, kuhs-mbbs-2023), so no redundant
    (programme, slug) unique constraint is added.
    """

    programme = models.ForeignKey(
        Programme, on_delete=models.PROTECT, related_name="editions"
    )
    slug = models.SlugField(max_length=64, unique=True)
    title = models.CharField(max_length=180)
    year = models.PositiveSmallIntegerField()
    issuing_body = models.CharField(max_length=160)
    source_url = models.URLField(blank=True)
    source_notes = models.TextField(blank=True)
    has_policy_hours = models.BooleanField(default=False)
    disclaimer = models.TextField(blank=True)
    is_default = models.BooleanField(default=False)
    checksum_sha256 = models.CharField(
        max_length=64, blank=True, validators=[SHA256_VALIDATOR]
    )
    imported_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("programme_id", "-year", "slug")
        constraints = (
            models.UniqueConstraint(
                fields=("programme",),
                condition=models.Q(is_default=True),
                name="one_default_edition_per_programme",
            ),
        )

    def _has_dependents(self, using):
        return (
            ProfessionalPhase.objects.using(using).filter(edition_id=self.pk).exists()
            or Subject.objects.using(using).filter(edition_id=self.pk).exists()
            or Competency.objects.using(using).filter(edition_id=self.pk).exists()
            or CurriculumImportLog.objects.using(using).filter(edition_id=self.pk).exists()
            or UserProfile.objects.using(using).filter(curriculum_edition_id=self.pk).exists()
        )

    def _validate_immutable_fields(self, persisted_slug, persisted_programme_id, *, check_slug, check_programme, using):
        errors = {}
        if check_slug and persisted_slug is not None and self.slug != persisted_slug:
            errors["slug"] = (
                "Curriculum edition slug is immutable once created so linked unit keys remain stable."
            )
        if (
            check_programme
            and persisted_programme_id is not None
            and self.programme_id != persisted_programme_id
            and self._has_dependents(using)
        ):
            errors["programme"] = (
                "Cannot reassign an edition to another programme while dependent records exist."
            )
        if errors:
            raise ValidationError(errors)

    def clean(self):
        if self._state.adding or not self.pk:
            return
        deferred = self.get_deferred_fields()
        check_slug = "slug" not in deferred
        check_programme = "programme" not in deferred and "programme_id" not in deferred
        if not check_slug and not check_programme:
            return
        persisted = (
            CurriculumEdition.objects.using(self._state.db)
            .filter(pk=self.pk)
            .values_list("slug", "programme_id")
            .first()
        )
        if persisted is not None:
            self._validate_immutable_fields(
                persisted[0],
                persisted[1],
                check_slug=check_slug,
                check_programme=check_programme,
                using=self._state.db,
            )

    def save(self, *args, **kwargs):
        # Enforces edition slug immutability and programme stability for normal
        # ORM writes (including partial update_fields and update_or_create).
        # QuerySet.update(), bulk_create(), and bulk_update() bypass save().
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        if is_insert:
            super().save(*args, **kwargs)
            return

        deferred = self.get_deferred_fields()
        if uf_set is None:
            updating_slug = "slug" not in deferred
            updating_programme = "programme" not in deferred and "programme_id" not in deferred
        else:
            updating_slug = "slug" in uf_set
            updating_programme = _updating_fk(uf_set, "programme")

        if not updating_slug and not updating_programme:
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            persisted = (
                CurriculumEdition.objects.using(db_alias)
                .select_for_update()
                .filter(pk=self.pk)
                .values_list("slug", "programme_id")
                .first()
            )
            if persisted is not None:
                self._validate_immutable_fields(
                    persisted[0],
                    persisted[1],
                    check_slug=updating_slug,
                    check_programme=updating_programme,
                    using=db_alias,
                )
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.slug})"


class ProfessionalPhase(models.Model):
    """Phase, year, or semester grouping within a curriculum edition."""

    edition = models.ForeignKey(
        CurriculumEdition, on_delete=models.CASCADE, related_name="phases"
    )
    slug = models.SlugField(max_length=64)
    name = models.CharField(max_length=80)
    ordinal = models.PositiveSmallIntegerField()
    is_approximate = models.BooleanField(
        default=False,
        help_text=(
            "True when phase assignments are approximate rather than specified "
            "by the official source edition (e.g. CBME 2018)."
        ),
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ("edition_id", "ordinal", "pk")
        constraints = (
            models.UniqueConstraint(
                fields=("edition", "slug"),
                name="unique_phase_slug_per_edition",
            ),
            models.UniqueConstraint(
                fields=("edition", "ordinal"),
                name="unique_phase_ordinal_per_edition",
            ),
            models.CheckConstraint(
                condition=models.Q(ordinal__gte=1),
                name="phase_ordinal_positive",
            ),
        )

    def clean(self):
        if (
            self.pk
            and self.edition_id
            and self.subjects.exclude(edition_id=self.edition_id).exists()
        ):
            raise ValidationError(
                {
                    "edition": (
                        "Cannot move a phase to another edition while subjects "
                        "from the original edition are assigned to it."
                    )
                }
            )

    def _validate_edition_for_save(self, using):
        if self.edition_id and (
            Subject.objects.using(using)
            .filter(phase_id=self.pk)
            .exclude(edition_id=self.edition_id)
            .exists()
            or UserProfile.objects.using(using)
            .filter(current_phase_id=self.pk)
            .exclude(curriculum_edition_id=self.edition_id)
            .exists()
        ):
            raise ValidationError(
                {
                    "edition": (
                        "Cannot move a phase to another edition while subjects "
                        "or user profiles from the original edition reference it."
                    )
                }
            )

    def save(self, *args, **kwargs):
        # Enforces edition consistency for normal ORM writes including partial saves.
        # bulk_create(), bulk_update(), and QuerySet.update() bypass save().
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        if is_insert or not _updating_fk(uf_set, "edition"):
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            ProfessionalPhase.objects.using(db_alias).select_for_update().filter(
                pk=self.pk
            ).values_list("pk", flat=True).first()
            self._validate_edition_for_save(db_alias)
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.edition.slug} · {self.name}"


class Subject(models.Model):
    """Curriculum subject within an edition (e.g. AN, PY, BI for CBME 2018).

    Cross-edition phase integrity is enforced in clean()/save(). Because Django
    bulk operations (bulk_create, bulk_update, QuerySet.update) bypass save(),
    importers performing bulk writes must validate phase.edition_id == edition_id.
    """

    edition = models.ForeignKey(
        CurriculumEdition, on_delete=models.CASCADE, related_name="subjects"
    )
    phase = models.ForeignKey(
        ProfessionalPhase,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="subjects",
    )
    code = models.CharField(max_length=16)
    name = models.CharField(max_length=140)
    volume = models.CharField(max_length=16, blank=True)
    sort_order = models.PositiveSmallIntegerField()
    source_pages = models.CharField(max_length=40, blank=True)
    department_label = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ("edition_id", "sort_order", "code", "pk")
        constraints = (
            models.UniqueConstraint(
                fields=("edition", "code"),
                name="unique_subject_code_per_edition",
            ),
        )
        indexes = (
            models.Index(
                fields=("edition", "sort_order"),
                name="subject_edition_sort_idx",
            ),
        )

    def clean(self):
        _validate_phase_matches_edition(
            self.edition_id, self.phase_id, using=self._state.db
        )

    def save(self, *args, **kwargs):
        # Enforces cross-edition phase validation for normal ORM writes, including
        # partial update_fields saves (both field names and *_id attnames).
        # Reads authoritative DB values rather than cached related objects.
        # bulk_create(), bulk_update(), and QuerySet.update() bypass this hook.
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        updating_edition = _updating_fk(uf_set, "edition")
        updating_phase = _updating_fk(uf_set, "phase")

        if not is_insert and not updating_edition and not updating_phase:
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            if is_insert or (updating_edition and updating_phase):
                effective_edition_id = self.edition_id
                effective_phase_id = self.phase_id
            else:
                persisted = (
                    Subject.objects.using(db_alias)
                    .select_for_update()
                    .filter(pk=self.pk)
                    .values_list("edition_id", "phase_id")
                    .first()
                )
                if persisted is None:
                    effective_edition_id = self.edition_id
                    effective_phase_id = self.phase_id
                else:
                    persisted_edition_id, persisted_phase_id = persisted
                    effective_edition_id = (
                        self.edition_id if updating_edition else persisted_edition_id
                    )
                    effective_phase_id = (
                        self.phase_id if updating_phase else persisted_phase_id
                    )
            _validate_phase_matches_edition(
                effective_edition_id, effective_phase_id, using=db_alias, lock=True
            )
            if not is_insert and updating_edition and effective_edition_id:
                if (
                    Competency.objects.using(db_alias)
                    .filter(subject_id=self.pk)
                    .exclude(edition_id=effective_edition_id)
                    .exists()
                ):
                    raise ValidationError(
                        {
                            "edition": (
                                "Cannot move a subject to another edition while "
                                "competencies from the original edition belong to it."
                            )
                        }
                    )
                if (
                    CompetencyIntegration.objects.using(db_alias)
                    .filter(host_subject_id=self.pk)
                    .exclude(competency__edition_id=effective_edition_id)
                    .exists()
                ):
                    raise ValidationError(
                        {
                            "edition": (
                                "Cannot move a subject to another edition while "
                                "integrations from the original edition are hosted in it."
                            )
                        }
                    )
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} — {self.name}"


class Topic(models.Model):
    """Curriculum topic under a subject, keyed by source sequence number."""

    subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, related_name="topics"
    )
    seq = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=240)
    title_raw = models.TextField(blank=True)
    declared_competencies = models.PositiveSmallIntegerField(null=True, blank=True)
    declared_certifications = models.CharField(max_length=32, blank=True)
    source_pdf_page = models.PositiveSmallIntegerField(null=True, blank=True)
    source_printed_page = models.CharField(max_length=16, blank=True)

    class Meta:
        ordering = ("subject_id", "seq", "pk")
        constraints = (
            models.UniqueConstraint(
                fields=("subject", "seq"),
                name="unique_topic_seq_per_subject",
            ),
        )

    def clean(self):
        if (
            self.pk
            and self.subject_id
            and self.competencies.exclude(subject_id=self.subject_id).exists()
        ):
            raise ValidationError(
                {
                    "subject": (
                        "Cannot move a topic to another subject while competencies "
                        "from the original subject belong to it."
                    )
                }
            )

    def save(self, *args, **kwargs):
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        if is_insert or not _updating_fk(uf_set, "subject"):
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            Topic.objects.using(db_alias).select_for_update().filter(
                pk=self.pk
            ).values_list("pk", flat=True).first()
            if (
                self.subject_id
                and Competency.objects.using(db_alias)
                .filter(topic_id=self.pk)
                .exclude(subject_id=self.subject_id)
                .exists()
            ):
                raise ValidationError(
                    {
                        "subject": (
                            "Cannot move a topic to another subject while "
                            "competencies from the original subject belong to it."
                        )
                    }
                )
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.seq}. {self.title}"


class Competency(models.Model):
    """Canonical owning competency record scoped to a CurriculumEdition.

    Code prefixes do not always match owning subject codes (e.g. PF27.21 under PE).
    Original source code, wording, core flag, and certification text are preserved.
    """

    edition = models.ForeignKey(
        CurriculumEdition, on_delete=models.CASCADE, related_name="competencies"
    )
    subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, related_name="competencies"
    )
    topic = models.ForeignKey(
        Topic, on_delete=models.CASCADE, related_name="competencies"
    )
    code = models.CharField(max_length=24)
    code_raw = models.CharField(max_length=32, blank=True)
    wording = models.TextField()
    source_wording = models.TextField()
    domain = models.CharField(max_length=32, blank=True)
    level = models.CharField(max_length=24, blank=True)
    core_status = models.CharField(max_length=8, blank=True)
    core_raw = models.CharField(max_length=8, blank=True)
    tl_methods = models.TextField(blank=True)
    assessment_methods = models.TextField(blank=True)
    cert_required_raw = models.CharField(max_length=64, blank=True)
    cert_required_count = models.PositiveSmallIntegerField(null=True, blank=True)
    is_aetcom_linked = models.BooleanField(default=False)
    aetcom_ref = models.CharField(max_length=120, blank=True)
    suitability_3d = models.CharField(max_length=12, blank=True)
    simulation_suitability = models.CharField(max_length=12, blank=True)
    defect_flags = models.JSONField(default=list, blank=True)
    source_pdf_page = models.PositiveSmallIntegerField(null=True, blank=True)
    source_printed_page = models.CharField(max_length=16, blank=True)
    notes_file = models.CharField(max_length=40, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("edition_id", "subject_id", "topic_id", "code", "pk")
        verbose_name_plural = "competencies"
        constraints = (
            models.UniqueConstraint(
                fields=("edition", "code"),
                name="unique_competency_code_per_edition",
            ),
        )
        indexes = (
            models.Index(
                fields=("subject", "topic"),
                name="comp_subject_topic_idx",
            ),
            models.Index(
                fields=("edition", "core_status"),
                name="comp_edition_core_idx",
            ),
            models.Index(
                fields=("edition", "level"),
                name="comp_edition_level_idx",
            ),
            models.Index(
                fields=("edition", "domain"),
                name="comp_edition_domain_idx",
            ),
            models.Index(
                fields=("edition", "is_aetcom_linked"),
                name="comp_edition_aetcom_idx",
            ),
            models.Index(
                fields=("edition", "is_active"),
                name="comp_edition_active_idx",
            ),
        )

    @property
    def stable_key(self):
        return f"{self.edition.slug}:{self.code}"

    def clean(self):
        errors = {}
        if self.defect_flags is not None and not isinstance(self.defect_flags, list):
            errors["defect_flags"] = "Defect flags must be stored as a JSON list."
        if not self._state.adding and self.pk and "source_wording" not in self.get_deferred_fields():
            persisted_source = (
                Competency.objects.using(self._state.db)
                .filter(pk=self.pk)
                .values_list("source_wording", flat=True)
                .first()
            )
            if persisted_source is not None and self.source_wording != persisted_source:
                errors["source_wording"] = (
                    "Original source wording is immutable once persisted. Edit 'wording' for reviewed display changes."
                )
        try:
            _validate_competency_ownership(
                self.edition_id,
                self.subject_id,
                self.topic_id,
                using=self._state.db,
            )
        except ValidationError as exc:
            errors.update(exc.message_dict)
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        # Enforces source_wording immutability, edition -> subject -> topic
        # consistency, and existing integration/link invariants for normal ORM
        # writes including partial update_fields saves.
        # bulk_create(), bulk_update(), and QuerySet.update() bypass this hook.
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        deferred = self.get_deferred_fields()
        updating_edition = _updating_fk(uf_set, "edition")
        updating_subject = _updating_fk(uf_set, "subject")
        updating_topic = _updating_fk(uf_set, "topic")
        updating_code = uf_set is None or "code" in uf_set
        updating_flags = uf_set is None or "defect_flags" in uf_set
        if uf_set is None:
            updating_source_wording = "source_wording" not in deferred
        else:
            updating_source_wording = "source_wording" in uf_set

        if updating_flags and self.defect_flags is not None and not isinstance(
            self.defect_flags, list
        ):
            raise ValidationError(
                {"defect_flags": "Defect flags must be stored as a JSON list."}
            )

        if not is_insert and not (
            updating_edition
            or updating_subject
            or updating_topic
            or updating_code
            or updating_source_wording
        ):
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            persisted = None
            if not is_insert:
                persisted = (
                    Competency.objects.using(db_alias)
                    .select_for_update()
                    .filter(pk=self.pk)
                    .values_list("edition_id", "subject_id", "topic_id", "source_wording")
                    .first()
                )
            if persisted is not None and updating_source_wording:
                if self.source_wording != persisted[3]:
                    raise ValidationError(
                        {
                            "source_wording": (
                                "Original source wording is immutable once persisted. "
                                "Edit 'wording' for reviewed display changes."
                            )
                        }
                    )

            if is_insert or persisted is None:
                effective_edition_id = self.edition_id
                effective_subject_id = self.subject_id
                effective_topic_id = self.topic_id
            else:
                p_ed, p_sub, p_top, _p_src = persisted
                effective_edition_id = self.edition_id if updating_edition else p_ed
                effective_subject_id = self.subject_id if updating_subject else p_sub
                effective_topic_id = self.topic_id if updating_topic else p_top

            _validate_competency_ownership(
                effective_edition_id,
                effective_subject_id,
                effective_topic_id,
                using=db_alias,
                lock=True,
            )
            if not is_insert and updating_edition and effective_edition_id:
                if (
                    CompetencyIntegration.objects.using(db_alias)
                    .filter(competency_id=self.pk)
                    .exclude(host_subject__edition_id=effective_edition_id)
                    .exists()
                ):
                    raise ValidationError(
                        {
                            "edition": (
                                "Cannot move a competency to another edition while "
                                "integrations from the original edition reference it."
                            )
                        }
                    )
            if not is_insert and updating_subject and effective_subject_id:
                if (
                    CompetencyIntegration.objects.using(db_alias)
                    .filter(competency_id=self.pk, host_subject_id=effective_subject_id)
                    .exists()
                ):
                    raise ValidationError(
                        {
                            "subject": (
                                "Cannot reassign ownership to a subject that already "
                                "hosts an integration link for this competency."
                            )
                        }
                    )
            if not is_insert and (updating_edition or updating_code) and effective_edition_id:
                if CurriculumLink.objects.using(db_alias).filter(competency_id=self.pk).exists():
                    effective_code = self.code
                    if not updating_code:
                        persisted_code = (
                            Competency.objects.using(db_alias)
                            .filter(pk=self.pk)
                            .values_list("code", flat=True)
                            .first()
                        )
                        if persisted_code is not None:
                            effective_code = persisted_code
                    ed_slug = (
                        CurriculumEdition.objects.using(db_alias)
                        .filter(pk=effective_edition_id)
                        .values_list("slug", flat=True)
                        .first()
                    )
                    expected_unit = f"{ed_slug}:{effective_code}" if ed_slug else None
                    if (
                        expected_unit
                        and CurriculumLink.objects.using(db_alias)
                        .filter(competency_id=self.pk)
                        .exclude(unit=expected_unit)
                        .exists()
                    ):
                        raise ValidationError(
                            {
                                "code" if updating_code else "edition": (
                                    "Cannot change a competency's edition or code while "
                                    "curriculum links reference its existing unit key."
                                )
                            }
                        )
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} — {self.wording[:60]}"


class CompetencyIntegration(models.Model):
    """Resolved cross-subject integration link (unique per host subject + competency).

    Duplicate source occurrences and unresolved references are recorded in
    CurriculumImportLog.report_json rather than duplicated or fabricated here.
    """

    TYPE_VERTICAL = "vertical"
    TYPE_HORIZONTAL = "horizontal"
    TYPE_BOTH = "both"
    TYPE_HOSTED = "hosted"
    TYPE_CHOICES = [
        (TYPE_VERTICAL, "Vertical"),
        (TYPE_HORIZONTAL, "Horizontal"),
        (TYPE_BOTH, "Vertical and Horizontal"),
        (TYPE_HOSTED, "Hosted"),
    ]

    host_subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, related_name="hosted_integrations"
    )
    competency = models.ForeignKey(
        Competency, on_delete=models.CASCADE, related_name="integrations"
    )
    integration_type = models.CharField(
        max_length=16, choices=TYPE_CHOICES, default=TYPE_HOSTED
    )
    raw_code = models.CharField(max_length=32, blank=True)
    vertical_raw = models.TextField(blank=True)
    horizontal_raw = models.TextField(blank=True)
    source_pdf_page = models.PositiveSmallIntegerField(null=True, blank=True)
    source_flag = models.CharField(max_length=64, blank=True)
    audit_notes = models.TextField(blank=True)

    class Meta:
        ordering = ("host_subject_id", "competency_id", "pk")
        constraints = (
            models.UniqueConstraint(
                fields=("host_subject", "competency"),
                name="unique_integration_per_host_competency",
            ),
        )
        indexes = (
            models.Index(
                fields=("host_subject", "integration_type"),
                name="integ_host_type_idx",
            ),
        )

    def clean(self):
        _validate_integration_ownership(
            self.host_subject_id, self.competency_id, using=self._state.db
        )

    def save(self, *args, **kwargs):
        # Enforces same-edition and cross-subject invariants for normal ORM writes
        # including partial update_fields saves. Bulk writes bypass save().
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        updating_host = _updating_fk(uf_set, "host_subject")
        updating_comp = _updating_fk(uf_set, "competency")

        if not is_insert and not updating_host and not updating_comp:
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            if is_insert or (updating_host and updating_comp):
                effective_host_id = self.host_subject_id
                effective_comp_id = self.competency_id
            else:
                persisted = (
                    CompetencyIntegration.objects.using(db_alias)
                    .select_for_update()
                    .filter(pk=self.pk)
                    .values_list("host_subject_id", "competency_id")
                    .first()
                )
                if persisted is None:
                    effective_host_id = self.host_subject_id
                    effective_comp_id = self.competency_id
                else:
                    p_host, p_comp = persisted
                    effective_host_id = self.host_subject_id if updating_host else p_host
                    effective_comp_id = self.competency_id if updating_comp else p_comp

            _validate_integration_ownership(
                effective_host_id, effective_comp_id, using=db_alias, lock=True
            )
            super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.competency.code} hosted in {self.host_subject.code} ({self.integration_type})"


class CurriculumImportLog(models.Model):
    """Audit record for curriculum import runs (dry-run commands must write 0 rows).

    Stores aggregate counts, checksums, duplicate occurrences, and unresolved
    references in report_json. Must not contain secrets or personal data.
    """

    STATUS_COMPLETED = "completed"
    STATUS_PARTIAL = "partial"
    STATUS_FAILED = "failed"
    STATUS_CHOICES = [
        (STATUS_COMPLETED, "Completed"),
        (STATUS_PARTIAL, "Partial"),
        (STATUS_FAILED, "Failed"),
    ]

    edition = models.ForeignKey(
        CurriculumEdition, on_delete=models.PROTECT, related_name="import_logs"
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="curriculum_import_logs",
    )
    source_revision = models.CharField(max_length=64, blank=True)
    checksum_sha256 = models.CharField(
        max_length=64, blank=True, validators=[SHA256_VALIDATOR]
    )
    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default=STATUS_COMPLETED
    )
    dry_run = models.BooleanField(default=False)
    created_count = models.PositiveIntegerField(default=0)
    updated_count = models.PositiveIntegerField(default=0)
    skipped_count = models.PositiveIntegerField(default=0)
    duplicate_count = models.PositiveIntegerField(default=0)
    unresolved_count = models.PositiveIntegerField(default=0)
    warning_count = models.PositiveIntegerField(default=0)
    error_count = models.PositiveIntegerField(default=0)
    error_summary = models.TextField(blank=True)
    report_json = models.JSONField(default=dict, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")

    def __str__(self):
        return f"{self.edition.slug} import ({self.status}, created={self.created_count})"


class AssetAttribution(models.Model):
    """Provenance, licensing, de-identification, and review tracking for media assets.

    Licence verification and academic review are tracked separately. New records
    are unverified by default and cannot be marked verified without verifier
    identity, timestamp, source, licence code, and attribution text.
    """

    TYPE_MODEL_3D = "model_3d"
    TYPE_IMAGE = "image"
    TYPE_HISTOLOGY = "histology_slide"
    TYPE_RADIOLOGY = "radiology"
    TYPE_DIAGRAM = "diagram"
    TYPE_AUDIO = "audio"
    TYPE_SIMULATION = "simulation_media"
    TYPE_OTHER = "other"
    TYPE_CHOICES = [
        (TYPE_MODEL_3D, "3D model (GLB/GLTF/Three.js)"),
        (TYPE_IMAGE, "Educational image"),
        (TYPE_HISTOLOGY, "Histology slide"),
        (TYPE_RADIOLOGY, "Radiology example"),
        (TYPE_DIAGRAM, "Interactive diagram"),
        (TYPE_AUDIO, "Audio clip"),
        (TYPE_SIMULATION, "Simulation media"),
        (TYPE_OTHER, "Other asset"),
    ]

    REVIEW_PENDING = "pending"
    REVIEW_APPROVED = "approved"
    REVIEW_REJECTED = "rejected"
    REVIEW_CHOICES = [
        (REVIEW_PENDING, "Pending academic review"),
        (REVIEW_APPROVED, "Academically approved"),
        (REVIEW_REJECTED, "Rejected"),
    ]

    title = models.CharField(max_length=180)
    asset_type = models.CharField(
        max_length=32, choices=TYPE_CHOICES, default=TYPE_IMAGE
    )
    storage_path = models.CharField(max_length=255, blank=True)
    source_name = models.CharField(max_length=160)
    source_url = models.URLField(blank=True)
    doi = models.CharField(max_length=120, blank=True)
    licence_code = models.CharField(max_length=80, blank=True)
    attribution_text = models.TextField(blank=True)
    modification_notes = models.TextField(blank=True)
    licence_verified = models.BooleanField(default=False)
    verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="verified_asset_attributions",
    )
    verified_at = models.DateTimeField(null=True, blank=True)
    academic_review_status = models.CharField(
        max_length=16, choices=REVIEW_CHOICES, default=REVIEW_PENDING
    )
    consent_required = models.BooleanField(default=False)
    deidentification_confirmed = models.BooleanField(default=False)
    checksum_sha256 = models.CharField(
        max_length=64, blank=True, validators=[SHA256_VALIDATOR]
    )
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("title", "pk")
        constraints = (
            models.CheckConstraint(
                condition=(
                    models.Q(licence_verified=False, verified_by__isnull=True, verified_at__isnull=True)
                    | models.Q(licence_verified=True, verified_by__isnull=False, verified_at__isnull=False)
                ),
                name="asset_verification_evidence_consistent",
            ),
        )
        indexes = (
            models.Index(
                fields=("licence_verified", "academic_review_status"),
                name="asset_review_state_idx",
            ),
        )

    @property
    def is_publication_eligible(self):
        return bool(
            self.licence_verified
            and self.verified_by_id
            and self.verified_at
            and self.licence_code.strip()
            and self.attribution_text.strip()
            and self.source_name.strip()
            and self.academic_review_status == self.REVIEW_APPROVED
            and (not self.consent_required or self.deidentification_confirmed)
        )

    def _validate_verification(
        self,
        *,
        licence_verified,
        verified_by_id,
        verified_at,
        source_name,
        licence_code,
        attribution_text,
    ):
        errors = {}
        if licence_verified:
            if not verified_by_id:
                errors["verified_by"] = "Verified licences require a verifier."
            if not verified_at:
                errors["verified_at"] = "Verified licences require a verification timestamp."
            if not (source_name or "").strip():
                errors["source_name"] = "Verified licences require a source organisation."
            if not (licence_code or "").strip():
                errors["licence_code"] = "Verified licences require licence information."
            if not (attribution_text or "").strip():
                errors["attribution_text"] = "Verified licences require attribution text."
        else:
            if verified_by_id or verified_at:
                errors["licence_verified"] = (
                    "Verifier and verification timestamp may only be set when "
                    "licence_verified is True."
                )
        if errors:
            raise ValidationError(errors)

    def clean(self):
        self._validate_verification(
            licence_verified=self.licence_verified,
            verified_by_id=self.verified_by_id,
            verified_at=self.verified_at,
            source_name=self.source_name,
            licence_code=self.licence_code,
            attribution_text=self.attribution_text,
        )

    def save(self, *args, **kwargs):
        preserved_uf, uf_set = _normalize_update_fields(kwargs.get("update_fields"))
        if preserved_uf is not None:
            kwargs["update_fields"] = preserved_uf

        is_insert = kwargs.get("force_insert") or self._state.adding or self.pk is None
        watched = {
            "licence_verified",
            "verified_by",
            "verified_by_id",
            "verified_at",
            "source_name",
            "licence_code",
            "attribution_text",
        }
        if not is_insert and uf_set is not None and not (uf_set & watched):
            super().save(*args, **kwargs)
            return

        db_alias = _write_db_alias(self, kwargs)
        with transaction.atomic(using=db_alias):
            if is_insert or uf_set is None:
                vals = {
                    "licence_verified": self.licence_verified,
                    "verified_by_id": self.verified_by_id,
                    "verified_at": self.verified_at,
                    "source_name": self.source_name,
                    "licence_code": self.licence_code,
                    "attribution_text": self.attribution_text,
                }
            else:
                persisted = (
                    AssetAttribution.objects.using(db_alias)
                    .select_for_update()
                    .filter(pk=self.pk)
                    .values(
                        "licence_verified",
                        "verified_by_id",
                        "verified_at",
                        "source_name",
                        "licence_code",
                        "attribution_text",
                    )
                    .first()
                )
                if persisted is None:
                    vals = {
                        "licence_verified": self.licence_verified,
                        "verified_by_id": self.verified_by_id,
                        "verified_at": self.verified_at,
                        "source_name": self.source_name,
                        "licence_code": self.licence_code,
                        "attribution_text": self.attribution_text,
                    }
                else:
                    vals = {
                        "licence_verified": self.licence_verified
                        if "licence_verified" in uf_set
                        else persisted["licence_verified"],
                        "verified_by_id": self.verified_by_id
                        if _updating_fk(uf_set, "verified_by")
                        else persisted["verified_by_id"],
                        "verified_at": self.verified_at
                        if "verified_at" in uf_set
                        else persisted["verified_at"],
                        "source_name": self.source_name
                        if "source_name" in uf_set
                        else persisted["source_name"],
                        "licence_code": self.licence_code
                        if "licence_code" in uf_set
                        else persisted["licence_code"],
                        "attribution_text": self.attribution_text
                        if "attribution_text" in uf_set
                        else persisted["attribution_text"],
                    }
            self._validate_verification(**vals)
            super().save(*args, **kwargs)

    def __str__(self):
        state = "verified" if self.licence_verified else "unverified"
        return f"{self.title} ({self.licence_code or 'no licence'}, {state})"


class CompetencyBookmark(models.Model):
    """Per-learner bookmark for a curriculum competency (separate from legacy Bookmark.key)."""

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="competency_bookmarks",
    )
    competency = models.ForeignKey(
        Competency,
        on_delete=models.CASCADE,
        related_name="learner_bookmarks",
    )
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")
        constraints = (
            models.UniqueConstraint(
                fields=("student", "competency"),
                name="one_bookmark_per_student_competency",
            ),
        )

    def __str__(self):
        return f"{self.student_id}:{self.competency_id}"


class PracticeSet(models.Model):
    """Saved formative practice filter set. Attempts never alter official course grades."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="practice_sets",
    )
    title = models.CharField(max_length=160)
    edition = models.ForeignKey(
        CurriculumEdition,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="practice_sets",
    )
    subject = models.ForeignKey(
        Subject,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="practice_sets",
    )
    topic = models.ForeignKey(
        Topic,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="practice_sets",
    )
    competency = models.ForeignKey(
        Competency,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="practice_sets",
    )
    core_only = models.BooleanField(default=False)
    question_count = models.PositiveSmallIntegerField(default=10)
    timed_minutes = models.PositiveSmallIntegerField(default=0)
    instant_rationale = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")

    def __str__(self):
        return self.title


class PracticeSetAttempt(models.Model):
    """Formative practice attempt snapshot kept completely separate from official Attempt."""

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="practice_set_attempts",
    )
    practice_set = models.ForeignKey(
        PracticeSet,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="attempts",
    )
    title_snapshot = models.CharField(max_length=160)
    score = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=0)
    answers = models.JSONField(default=list)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created", "-pk")

    def __str__(self):
        return f"{self.title_snapshot} ({self.score}/{self.total})"


class RevisionCardState(models.Model):
    """Leitner 5-box spaced-repetition state derived from real assessed Attempt evidence."""

    RESULT_CORRECT = "correct"
    RESULT_INCORRECT = "incorrect"
    RESULT_CHOICES = [
        (RESULT_CORRECT, "Correct"),
        (RESULT_INCORRECT, "Incorrect"),
    ]

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="revision_cards",
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="revision_cards",
    )
    box = models.PositiveSmallIntegerField(default=1)
    next_due_at = models.DateTimeField(db_index=True)
    last_result = models.CharField(
        max_length=16, choices=RESULT_CHOICES, default=RESULT_INCORRECT
    )
    last_attempt_id = models.PositiveIntegerField(null=True, blank=True)
    last_answer_token = models.CharField(max_length=100, blank=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("next_due_at", "pk")
        constraints = (
            models.UniqueConstraint(
                fields=("student", "question"),
                name="one_revision_card_per_student_question",
            ),
            models.CheckConstraint(
                condition=models.Q(box__gte=1, box__lte=5),
                name="revision_box_between_1_and_5",
            ),
        )
        indexes = (
            models.Index(
                fields=("student", "next_due_at"),
                name="revcard_student_due_idx",
            ),
        )

    def __str__(self):
        return f"u{self.student_id}/q{self.question_id} box={self.box}"


class Rubric(models.Model):
    """Published versions are retained so earlier responses keep their original task."""

    class Kind(models.TextChoices):
        PRESCRIPTION = "prescription", "Prescription audit"
        REPORT = "report", "Forensic report"
        REFLECTION = "reflection", "AETCOM reflection"

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="rubrics")
    kind = models.CharField(max_length=16, choices=Kind.choices)
    prompt = models.TextField(max_length=2000)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["lesson"], condition=models.Q(active=True), name="one_active_lesson_rubric"
            ),
        ]


class RubricCriterion(models.Model):
    rubric = models.ForeignKey(Rubric, on_delete=models.CASCADE, related_name="criteria")
    description = models.CharField(max_length=200)

    class Meta:
        ordering = ["pk"]


class RubricSubmission(models.Model):
    rubric = models.ForeignKey(Rubric, on_delete=models.PROTECT, related_name="submissions")
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="rubric_submissions"
    )
    response = models.TextField(max_length=6000)
    submitted_at = models.DateTimeField(auto_now_add=True)
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="rubric_reviews",
        null=True, blank=True,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    marks = models.JSONField(default=list, blank=True)
    feedback = models.TextField(max_length=3000, blank=True)

    class Meta:
        ordering = ["-submitted_at", "-pk"]
        constraints = [
            models.UniqueConstraint(fields=["rubric", "student"], name="one_response_per_rubric"),
            models.CheckConstraint(
                condition=~models.Q(student=models.F("reviewer")), name="no_rubric_self_review"
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(reviewer__isnull=True, reviewed_at__isnull=True, feedback="", marks=[])
                    | (models.Q(reviewer__isnull=False, reviewed_at__isnull=False)
                       & ~models.Q(feedback="") & ~models.Q(marks=[]))
                ),
                name="consistent_rubric_review",
            ),
        ]


class PracticalStation(models.Model):
    """Formative OSCE/OSPE practice station attached to a lesson (MBBS-044).

    Never alters official quiz Attempt grades, LessonProgress, or certification.
    """

    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_CLOSED = "closed"
    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_PUBLISHED, "Published"),
        (STATUS_CLOSED, "Closed"),
    ]

    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="practical_stations"
    )
    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default=STATUS_DRAFT, db_index=True
    )
    published_version = models.ForeignKey(
        "PracticalStationVersion",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    edit_revision = models.PositiveIntegerField(
        default=1,
        help_text="Monotonic edit counter incremented on every save, publish, or close.",
    )
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("pk",)

    def __str__(self):
        v = self.published_version or self.versions.order_by("-version_number").first()
        title = v.title if v else f"Station {self.pk}"
        return f"{self.lesson.title} · {title} ({self.status})"


class PracticalStationVersion(models.Model):
    """Immutable snapshot of a station's instructions, timing, sections, checklist, and debrief."""

    TYPE_OSCE = "osce"
    TYPE_OSPE = "ospe"
    TYPE_CHOICES = [
        (TYPE_OSCE, "OSCE"),
        (TYPE_OSPE, "OSPE"),
    ]

    station = models.ForeignKey(
        PracticalStation, on_delete=models.CASCADE, related_name="versions"
    )
    version_number = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=160)
    station_type = models.CharField(max_length=8, choices=TYPE_CHOICES, default=TYPE_OSPE)
    instructions = models.TextField(max_length=3000)
    duration_minutes = models.PositiveSmallIntegerField(default=5)
    sections = models.JSONField(default=list)
    checklist_items = models.JSONField(default=list)
    debrief = models.TextField(max_length=4000)
    diagram_image = models.FileField(
        upload_to="station_diagrams/%Y/%m/",
        blank=True,
        help_text="Immutable copy of an authorised course illustration.",
    )
    diagram_alt = models.CharField(max_length=240, blank=True)
    source_question = models.ForeignKey(
        Question,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="station_versions",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="authored_station_versions",
    )
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-version_number", "-pk")
        constraints = (
            models.UniqueConstraint(
                fields=("station", "version_number"),
                name="unique_station_version_number",
            ),
            models.CheckConstraint(
                condition=models.Q(duration_minutes__gte=1, duration_minutes__lte=120),
                name="station_duration_1_to_120",
            ),
        )

    def __str__(self):
        return f"{self.title} (v{self.version_number})"


class StationAttempt(models.Model):
    """One learner practice run pinned to the immutable station version active at start."""

    STATUS_IN_PROGRESS = "in_progress"
    STATUS_FINISHED = "finished"
    STATUS_SELF_ASSESSED = "self_assessed"
    STATUS_CHOICES = [
        (STATUS_IN_PROGRESS, "In progress"),
        (STATUS_FINISHED, "Finished (awaiting self-assessment)"),
        (STATUS_SELF_ASSESSED, "Self-assessed"),
    ]

    station = models.ForeignKey(
        PracticalStation, on_delete=models.PROTECT, related_name="attempts"
    )
    version = models.ForeignKey(
        PracticalStationVersion, on_delete=models.PROTECT, related_name="attempts"
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="station_attempts",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_IN_PROGRESS,
        db_index=True,
    )
    started_at = models.DateTimeField()
    deadline_at = models.DateTimeField()
    finished_at = models.DateTimeField(null=True, blank=True)
    elapsed_seconds = models.PositiveIntegerField(null=True, blank=True)
    is_late = models.BooleanField(default=False)
    self_assessed_at = models.DateTimeField(null=True, blank=True)
    self_assessment = models.JSONField(default=list, blank=True)
    self_notes = models.TextField(max_length=2000, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-started_at", "-pk")
        constraints = (
            models.UniqueConstraint(
                fields=("student", "station"),
                condition=models.Q(status="in_progress"),
                name="one_active_station_attempt_per_student",
            ),
            models.CheckConstraint(
                condition=models.Q(deadline_at__gte=models.F("started_at")),
                name="station_deadline_after_start",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(status="in_progress", finished_at__isnull=True)
                    | (~models.Q(status="in_progress") & models.Q(finished_at__isnull=False))
                ),
                name="station_finish_timestamp_consistent",
            ),
        )

    @property
    def completed_count(self):
        return sum(1 for row in (self.self_assessment or []) if row.get("status") == "done")

    @property
    def missed_count(self):
        return sum(1 for row in (self.self_assessment or []) if row.get("status") == "missed")

    def __str__(self):
        return f"u{self.student_id} / {self.version.title} v{self.version.version_number} ({self.status})"


class StationFacultyReview(models.Model):
    """Separate final formative checklist review by an authorised course instructor.

    Never modifies the learner's self-assessment and never awards certification.
    """

    attempt = models.OneToOneField(
        StationAttempt, on_delete=models.PROTECT, related_name="faculty_review"
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="station_reviews_received",
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="station_reviews_given",
    )
    station_version = models.ForeignKey(
        PracticalStationVersion,
        on_delete=models.PROTECT,
        related_name="faculty_reviews",
    )
    checklist_results = models.JSONField(default=list)
    feedback = models.TextField(max_length=3000)
    reviewed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-reviewed_at", "-pk")
        constraints = (
            models.CheckConstraint(
                condition=~models.Q(student=models.F("reviewer")),
                name="no_station_self_review",
            ),
            models.CheckConstraint(
                condition=~models.Q(feedback=""),
                name="station_review_feedback_nonempty",
            ),
        )

    def __str__(self):
        return f"Review for attempt {self.attempt_id} by u{self.reviewer_id}"
