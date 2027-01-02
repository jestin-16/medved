from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.files.uploadedfile import UploadedFile
from django.db import transaction
from django.db.models import Q

from .curriculum import PERIOD_CHOICES
from .models import (
    CHART_SECTIONS,
    Competency,
    Course,
    CourseResource,
    CurriculumEdition,
    FacultyApplication,
    Lesson,
    ProfessionalPhase,
    Question,
    RoleAuditEntry,
    Simulation,
    SimulationChoice,
    SimulationStep,
    UserProfile,
)
from .roles import FACULTY_GROUP_NAME, ensure_profile
from .services.assessments import validate_hotspot_config, validate_question_image
from .services.resources import (
    permitted_courses_for_resources,
    permitted_lessons_for_resources,
    validate_resource_file,
    validate_resource_relations,
)
from .services.scoring import validate_and_score_simulation

User = get_user_model()


def _split_name(full_name):
    parts = full_name.strip().split(None, 1)
    first = parts[0][:150] if parts else ""
    last = parts[1][:150] if len(parts) > 1 else ""
    return first, last


class StudentRegistrationForm(UserCreationForm):
    full_name = forms.CharField(
        max_length=150,
        label="Full name",
        widget=forms.TextInput(attrs={"autocomplete": "name"}),
    )
    email = forms.EmailField(
        label="Email address",
        widget=forms.EmailInput(attrs={"autocomplete": "email"}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("full_name", "username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        full_name = self.cleaned_data["full_name"].strip()
        first, last = _split_name(full_name)
        user.first_name = first
        user.last_name = last
        user.email = self.cleaned_data["email"]
        # Enforce safe defaults regardless of POST payload.
        user.is_staff = False
        user.is_superuser = False
        user.is_active = True
        if commit:
            user.save()
            UserProfile.objects.update_or_create(
                user=user, defaults={"full_name": full_name}
            )
        return user


class LegacySignupForm(UserCreationForm):
    """Preserves direct POST compatibility on /signup/ while validating optional fields."""

    full_name = forms.CharField(max_length=150, required=False, label="Full name")
    email = forms.EmailField(required=False, label="Email address")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)

    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()
        if email and User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        full_name = self.cleaned_data.get("full_name", "").strip()
        first, last = _split_name(full_name)
        user.first_name = first
        user.last_name = last
        user.email = self.cleaned_data.get("email", "")
        user.is_staff = False
        user.is_superuser = False
        user.is_active = True
        if commit:
            user.save()
            UserProfile.objects.update_or_create(
                user=user, defaults={"full_name": full_name}
            )
        return user


class FacultyRegistrationForm(StudentRegistrationForm):
    institution = forms.CharField(
        max_length=160,
        label="Institution",
        widget=forms.TextInput(attrs={"autocomplete": "organization"}),
    )
    department = forms.CharField(
        max_length=160,
        label="Department",
    )
    rationale = forms.CharField(
        required=False,
        label="Teaching notes (optional)",
        widget=forms.Textarea(attrs={"rows": 3}),
    )

    class Meta(StudentRegistrationForm.Meta):
        model = User
        fields = ("full_name", "username", "email", "institution", "department", "rationale")

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=True)
        institution = self.cleaned_data["institution"].strip()
        department = self.cleaned_data["department"].strip()
        rationale = self.cleaned_data.get("rationale", "").strip()
        profile = ensure_profile(user)
        profile.institution = institution
        profile.department = department
        profile.save(update_fields=["institution", "department", "updated"])
        FacultyApplication.objects.create(
            applicant=user,
            institution=institution,
            department=department,
            rationale=rationale,
            status=FacultyApplication.STATUS_PENDING,
        )
        RoleAuditEntry.objects.create(
            target=user,
            actor=user,
            action="submitted",
            note=f"{institution} / {department}",
        )
        return user


class FacultyApplyForm(forms.Form):
    institution = forms.CharField(max_length=160, label="Institution")
    department = forms.CharField(max_length=160, label="Department")
    rationale = forms.CharField(
        required=False,
        label="Teaching notes (optional)",
        widget=forms.Textarea(attrs={"rows": 3}),
    )


class ProfileForm(forms.Form):
    study_period = forms.ChoiceField(
        label="Programme, scheme and study period (optional)",
        choices=[("", "No study preference"), *PERIOD_CHOICES],
        required=False,
    )
    curriculum_edition = forms.ModelChoiceField(
        label="Curriculum edition (optional)",
        queryset=CurriculumEdition.objects.none(),
        required=False,
        empty_label="No edition selected",
    )
    current_phase = forms.ModelChoiceField(
        label="Current professional phase (optional)",
        queryset=ProfessionalPhase.objects.none(),
        required=False,
        empty_label="No phase selected",
    )
    full_name = forms.CharField(max_length=150, label="Full name")
    email = forms.EmailField(label="Email address")
    institution = forms.CharField(max_length=160, required=False, label="Institution")
    department = forms.CharField(max_length=160, required=False, label="Department")

    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
        self.fields["curriculum_edition"].queryset = CurriculumEdition.objects.select_related(
            "programme"
        ).order_by("programme__name", "-year", "slug")
        self.fields["current_phase"].queryset = ProfessionalPhase.objects.select_related(
            "edition"
        ).order_by("edition__slug", "ordinal", "pk")
        for fname in ("study_period", "curriculum_edition", "current_phase"):
            self.fields[fname].widget.attrs["data-themed-select"] = "1"

    def clean(self):
        cleaned = super().clean()
        edition = cleaned.get("curriculum_edition")
        phase = cleaned.get("current_phase")
        if phase and not edition:
            self.add_error(
                "current_phase",
                "Select a curriculum edition when choosing a professional phase.",
            )
        elif phase and edition and phase.edition_id != edition.pk:
            self.add_error(
                "current_phase",
                "Selected phase must belong to the selected curriculum edition.",
            )
        return cleaned

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        qs = User.objects.filter(email__iexact=email)
        if self.user is not None:
            qs = qs.exclude(pk=self.user.pk)
        if qs.exists():
            raise forms.ValidationError("Another account is already using this email.")
        return email


class FacultyLessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = (
            "course",
            "title",
            "atlas_topic",
            "body",
            "source_url",
            "planes_diagram",
            "published",
        )
        widgets = {
            "body": forms.Textarea(attrs={"rows": 8}),
        }

    def __init__(self, *args, user=None, lock_course=False, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None and not user.is_superuser:
            self.fields["course"].queryset = Course.objects.filter(instructor=user)
        if lock_course:
            self.fields["course"].disabled = True


class QuestionForm(forms.ModelForm):
    question_type = forms.ChoiceField(
        choices=Question.TYPE_CHOICES, required=False, initial=Question.TYPE_MCQ
    )
    hotspot_json_text = forms.CharField(
        required=False,
        label="Hotspot JSON (for hotspot questions)",
        widget=forms.Textarea(
            attrs={
                "rows": 4,
                "placeholder": '{"target_id": "a", "spots": [{"id": "a", "x": 30, "y": 40, "clue": "upper-left"}, {"id": "b", "x": 70, "y": 60, "clue": "lower-right"}]}',
            }
        ),
        help_text="Define 2–20 normalized spots (0..100%) and target_id (never exposed before submission).",
    )
    clear_image = forms.BooleanField(
        required=False, label="Remove attached image"
    )

    class Meta:
        model = Question
        fields = (
            "question_type",
            "objective",
            "prompt",
            "option_a",
            "option_b",
            "option_c",
            "option_d",
            "option_e",
            "correct",
            "expected_keywords",
            "model_answer",
            "image",
            "image_alt",
            "competencies",
            "explanation",
        )
        widgets = {
            "prompt": forms.Textarea(attrs={"rows": 3}),
            "expected_keywords": forms.Textarea(attrs={"rows": 2}),
            "model_answer": forms.Textarea(attrs={"rows": 3}),
            "explanation": forms.Textarea(attrs={"rows": 3}),
            "competencies": forms.SelectMultiple(attrs={"size": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["competencies"].queryset = (
            Competency.objects.select_related("edition", "subject")
            .filter(is_active=True)
            .order_by("edition__slug", "code")
        )
        self.fields["competencies"].required = False
        self.fields["image"].required = False
        self.fields["image_alt"].required = False
        if self.instance.pk and self.instance.hotspot_json:
            import json
            self.fields["hotspot_json_text"].initial = json.dumps(
                self.instance.hotspot_json, indent=2
            )

    def clean_image(self):
        uploaded = self.cleaned_data.get("image")
        if uploaded and isinstance(uploaded, UploadedFile):
            validate_question_image(uploaded)
        return uploaded

    def clean_competencies(self):
        selected = self.cleaned_data.get("competencies")
        if selected is None:
            return selected
        inactive = [c.code for c in selected if not c.is_active]
        if inactive:
            raise forms.ValidationError(
                f"Cannot tag inactive competencies: {', '.join(inactive)}."
            )
        return selected

    def clean(self):
        cleaned = super().clean()
        qtype = cleaned.get("question_type") or Question.TYPE_MCQ
        cleaned["question_type"] = qtype
        has_image = bool(
            (cleaned.get("image") and not cleaned.get("clear_image"))
            or (self.instance.pk and self.instance.image and not cleaned.get("clear_image"))
        )
        if has_image and not (cleaned.get("image_alt") or "").strip():
            self.add_error(
                "image_alt",
                "Provide an accessible description for the attached image (without revealing the answer).",
            )

        if qtype == Question.TYPE_MCQ:
            for field in ("option_a", "option_b", "option_c"):
                if not (cleaned.get(field) or "").strip():
                    self.add_error(field, "Required for multiple-choice questions.")
            d = (cleaned.get("option_d") or "").strip()
            e = (cleaned.get("option_e") or "").strip()
            if e and not d:
                self.add_error("option_d", "Fill option D before adding option E.")
            valid_letters = {"A", "B", "C"}
            if d:
                valid_letters.add("D")
            if d and e:
                valid_letters.add("E")
            correct = cleaned.get("correct")
            if not correct:
                self.add_error("correct", "Select the correct option.")
            elif correct not in valid_letters:
                self.add_error(
                    "correct",
                    f"Correct option must be one of: {', '.join(sorted(valid_letters))}.",
                )
        elif qtype == Question.TYPE_STRUCTURED:
            if not (cleaned.get("expected_keywords") or "").strip():
                self.add_error(
                    "expected_keywords",
                    "Enter comma-separated key concepts for evaluating structured answers.",
                )
            if not (cleaned.get("model_answer") or "").strip():
                self.add_error(
                    "model_answer",
                    "Provide a reference model answer for learner feedback.",
                )
        elif qtype == Question.TYPE_HOTSPOT:
            if not has_image:
                self.add_error(
                    "image", "Attach a PNG, JPEG, or WebP illustration for hotspot questions."
                )
            raw_json = (cleaned.get("hotspot_json_text") or "").strip()
            if not raw_json:
                self.add_error(
                    "hotspot_json_text",
                    "Provide hotspot JSON with at least 2 spots and target_id.",
                )
            else:
                import json
                try:
                    parsed = json.loads(raw_json)
                    validated = validate_hotspot_config(parsed)
                    cleaned["_validated_hotspot"] = validated
                    self.instance.hotspot_json = validated
                except ValueError:
                    self.add_error("hotspot_json_text", "Enter valid JSON.")
                except forms.ValidationError as exc:
                    self.add_error("hotspot_json_text", exc)
        return cleaned

    def save(self, commit=True):
        q = super().save(commit=False)
        if self.cleaned_data.get("clear_image"):
            q.image = ""
        if q.question_type == Question.TYPE_HOTSPOT and "_validated_hotspot" in self.cleaned_data:
            q.hotspot_json = self.cleaned_data["_validated_hotspot"]
        elif q.question_type != Question.TYPE_HOTSPOT and not self.cleaned_data.get("hotspot_json_text"):
            q.hotspot_json = {}
        if commit:
            q.save()
            self.save_m2m()
        return q

    def _post_clean(self):
        # Avoid ValueError when instance.full_clean() reports an error on non-form field hotspot_json
        opts = self._meta
        exclude = self._get_validation_exclusions()
        exclude.add("hotspot_json")
        if self._errors.get("image"):
            exclude.add("image")
        try:
            self.instance = forms.models.construct_instance(
                self, self.instance, opts.fields, opts.exclude
            )
        except forms.ValidationError as e:
            self._update_errors(e)
        if self.cleaned_data.get("clear_image"):
            self.instance.image = ""
        if "_validated_hotspot" in self.cleaned_data:
            self.instance.hotspot_json = self.cleaned_data["_validated_hotspot"]
        try:
            self.instance.full_clean(exclude=exclude, validate_unique=False)
        except forms.ValidationError as e:
            self._update_errors(e)


class AdminCourseCreateForm(forms.ModelForm):
    discipline = forms.ChoiceField(
        choices=Course._meta.get_field("discipline").choices,
        required=False,
        initial="medicine",
    )

    class Meta:
        model = Course
        fields = ("title", "discipline", "subject", "instructor", "open_enrolment")

    def clean_discipline(self):
        return self.cleaned_data.get("discipline") or "medicine"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["instructor"].queryset = User.objects.filter(
            is_active=True
        ).filter(
            Q(is_superuser=True)
            | Q(is_staff=True, groups__name=FACULTY_GROUP_NAME)
        ).distinct().order_by("username")


class CourseResourceForm(forms.ModelForm):
    visibility = forms.ChoiceField(
        choices=CourseResource.VISIBILITY_CHOICES,
        required=False,
        initial=CourseResource.VISIBILITY_ENROLLED,
        help_text="Public resources attached to a lesson stay private unless the lesson is published and marked as a public sample.",
    )

    class Meta:
        model = CourseResource
        fields = (
            "course",
            "lesson",
            "atlas_topic",
            "title",
            "resource_type",
            "visibility",
            "summary",
            "content",
            "file",
            "external_url",
            "approved_for_ai",
        )
        widgets = {
            "summary": forms.Textarea(attrs={"rows": 2}),
            "content": forms.Textarea(attrs={"rows": 6}),
        }

    def __init__(self, *args, user=None, lock_course=False, selected_course_id=None, **kwargs):
        self.user = user
        self.lock_course = lock_course
        super().__init__(*args, **kwargs)
        self.fields["course"].queryset = permitted_courses_for_resources(user)
        if lock_course:
            self.fields["course"].disabled = True

        # Determine active course for filtering lessons
        course_id = selected_course_id
        if lock_course and self.instance.pk and self.instance.course_id:
            course_id = self.instance.course_id
        elif course_id is None:
            if self.is_bound and self.data.get(self.add_prefix("course")):
                try:
                    course_id = int(self.data.get(self.add_prefix("course")))
                except (TypeError, ValueError):
                    course_id = None
            elif self.instance.pk and self.instance.course_id:
                course_id = self.instance.course_id
            elif self.initial.get("course"):
                init_c = self.initial["course"]
                course_id = init_c.pk if hasattr(init_c, "pk") else init_c

        self.fields["lesson"].queryset = permitted_lessons_for_resources(
            user, course_id=course_id
        )
        self.fields["lesson"].empty_label = "Course-level (no specific lesson)"

    def clean_visibility(self):
        val = self.cleaned_data.get("visibility")
        if val:
            return val
        if self.instance.pk and self.instance.visibility:
            return self.instance.visibility
        return CourseResource.VISIBILITY_ENROLLED

    def clean_file(self):
        uploaded = self.cleaned_data.get("file")
        if uploaded and isinstance(uploaded, UploadedFile):
            validate_resource_file(uploaded)
        return uploaded

    def clean(self):
        cleaned = super().clean()
        course = self.instance.course if (self.lock_course and self.instance.pk) else cleaned.get("course")
        lesson = cleaned.get("lesson")
        visibility = cleaned.get("visibility") or CourseResource.VISIBILITY_ENROLLED
        rel_errors = validate_resource_relations(course, lesson, visibility)
        for field_name, message in rel_errors.items():
            self.add_error(field_name, message)
        return cleaned


class SimulationForm(forms.ModelForm):
    class Meta:
        model = Simulation
        fields = (
            "course",
            "title",
            "discipline",
            "mode",
            "atlas_topic",
            "overview",
            "patient_context",
            "learning_objectives",
            "competencies",
            "published",
        )
        widgets = {
            "overview": forms.Textarea(attrs={"rows": 3}),
            "patient_context": forms.Textarea(attrs={"rows": 3}),
            "learning_objectives": forms.Textarea(attrs={"rows": 2}),
        }

    def __init__(self, *args, user=None, lock_course=False, **kwargs):
        self.lock_course = lock_course
        super().__init__(*args, **kwargs)
        if user is not None and not user.is_superuser:
            self.fields["course"].queryset = Course.objects.filter(instructor=user)
        if lock_course:
            self.fields["course"].disabled = True

        tags = self.fields["competencies"]
        tags.queryset = Competency.objects.filter(is_active=True).select_related("edition").order_by(
            "edition__slug", "code"
        )
        tags.label_from_instance = lambda c: f"{c.edition.slug} · {c}"

    def clean_published(self):
        publish = self.cleaned_data.get("published", False)
        if not publish:
            return False
        if not self.instance.pk:
            raise forms.ValidationError(
                "Save new simulations as a draft first, add steps and a valid outcome, then publish."
            )
        if self.instance.is_archived:
            raise forms.ValidationError(
                "Restore this archived simulation before publishing it."
            )
        validation = validate_and_score_simulation(self.instance)
        if not validation.valid:
            summary = " ".join(validation.errors[:3])
            if len(validation.errors) > 3:
                summary += f" (+{len(validation.errors) - 3} more issue(s).)"
            raise forms.ValidationError(
                f"Cannot publish simulation until validation issues are fixed: {summary}"
            )
        return True


class SimulationStepForm(forms.ModelForm):
    vitals_text = forms.CharField(
        required=False,
        label="Clinical vitals (optional, e.g. HR: 110 bpm, SpO2: 92%)",
    )

    class Meta:
        model = SimulationStep
        fields = ("step_order", "title", "prompt", "is_terminal", "media_url")
        labels = {"media_url": "Optional teaching media link (HTTPS)"}
        widgets = {"prompt": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        panels = dict(self.instance.chart_panels)
        for key in CHART_SECTIONS:
            self.fields[f"chart_{key}"] = forms.CharField(
                label=f"Chart · {key.title()} (optional)", required=False,
                max_length=3000, widget=forms.Textarea(attrs={"rows": 2}),
                initial=panels.get(key, ""),
            )
        if self.instance.pk and isinstance(self.instance.clinical_vitals, dict):
            self.fields["vitals_text"].initial = ", ".join(
                f"{k}: {v}" for k, v in self.instance.clinical_vitals.items()
            )

    def save(self, commit=True):
        step = super().save(commit=False)
        vitals = {}
        raw = (self.cleaned_data.get("vitals_text") or "").strip()
        if raw:
            for item in raw.split(","):
                if ":" in item:
                    k, v = item.split(":", 1)
                    if k.strip() and v.strip():
                        vitals[k.strip()] = v.strip()
        step.clinical_vitals = vitals
        step.chart_tabs = {
            key: self.cleaned_data[f"chart_{key}"] for key in CHART_SECTIONS
            if self.cleaned_data[f"chart_{key}"]
        }
        if commit:
            step.save()
        return step


class SimulationChoiceForm(forms.ModelForm):
    class Meta:
        model = SimulationChoice
        fields = ("label", "next_step", "is_optimal", "points", "feedback")
        widgets = {"feedback": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, simulation=None, **kwargs):
        self.simulation = simulation
        super().__init__(*args, **kwargs)
        if simulation is not None:
            self.fields["next_step"].queryset = simulation.steps.order_by("step_order", "pk")
            self.fields["next_step"].empty_label = "Select destination step…"

    def clean_next_step(self):
        next_step = self.cleaned_data.get("next_step")
        if (
            next_step is not None
            and self.simulation is not None
            and next_step.simulation_id != self.simulation.pk
        ):
            raise forms.ValidationError("Destination step must belong to this simulation.")
        return next_step
