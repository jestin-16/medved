from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.files.uploadedfile import UploadedFile
from django.db import transaction
from django.db.models import Q

from .curriculum import PERIOD_CHOICES
from .models import (
    Course,
    CourseResource,
    FacultyApplication,
    Lesson,
    Question,
    RoleAuditEntry,
    Simulation,
    SimulationChoice,
    SimulationStep,
    UserProfile,
)
from .roles import FACULTY_GROUP_NAME, ensure_profile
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
    full_name = forms.CharField(max_length=150, label="Full name")
    email = forms.EmailField(label="Email address")
    institution = forms.CharField(max_length=160, required=False, label="Institution")
    department = forms.CharField(max_length=160, required=False, label="Department")

    def __init__(self, *args, user=None, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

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

    class Meta:
        model = Question
        fields = (
            "question_type",
            "objective",
            "prompt",
            "option_a",
            "option_b",
            "option_c",
            "correct",
            "expected_keywords",
            "model_answer",
            "explanation",
        )
        widgets = {
            "prompt": forms.Textarea(attrs={"rows": 3}),
            "expected_keywords": forms.Textarea(attrs={"rows": 2}),
            "model_answer": forms.Textarea(attrs={"rows": 3}),
            "explanation": forms.Textarea(attrs={"rows": 3}),
        }

    def clean(self):
        cleaned = super().clean()
        qtype = cleaned.get("question_type") or Question.TYPE_MCQ
        cleaned["question_type"] = qtype
        if qtype == Question.TYPE_MCQ:
            for field in ("option_a", "option_b", "option_c", "correct"):
                if not cleaned.get(field):
                    self.add_error(field, "Required for multiple-choice questions.")
        else:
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
        return cleaned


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
        fields = ("step_order", "title", "prompt", "is_terminal")
        widgets = {"prompt": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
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
