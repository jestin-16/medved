from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.db.models import Q

from .models import (
    Course,
    FacultyApplication,
    Lesson,
    Question,
    RoleAuditEntry,
    UserProfile,
)
from .roles import FACULTY_GROUP_NAME, ensure_profile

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
    class Meta:
        model = Question
        fields = (
            "objective",
            "prompt",
            "option_a",
            "option_b",
            "option_c",
            "correct",
            "explanation",
        )
        widgets = {
            "prompt": forms.Textarea(attrs={"rows": 3}),
            "explanation": forms.Textarea(attrs={"rows": 3}),
        }


class AdminCourseCreateForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ("title", "instructor", "open_enrolment")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["instructor"].queryset = User.objects.filter(
            is_active=True
        ).filter(
            Q(is_superuser=True)
            | Q(is_staff=True, groups__name=FACULTY_GROUP_NAME)
        ).distinct().order_by("username")
