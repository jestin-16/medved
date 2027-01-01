"""Authentication, registration, profile, and faculty application views."""

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from ..forms import (
    FacultyApplyForm,
    FacultyRegistrationForm,
    LegacySignupForm,
    ProfileForm,
    StudentRegistrationForm,
    _split_name,
)
from ..models import Bookmark, FacultyApplication, RoleAuditEntry
from ..roles import ensure_profile, is_faculty_user, safe_login_redirect_url


def claim_saved(request):
    keys = request.session.pop("saved", [])
    if keys:
        Bookmark.objects.bulk_create(
            [Bookmark(student=request.user, key=key) for key in keys],
            ignore_conflicts=True,
        )


class StudentLogin(LoginView):
    template_name = "learning/login.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        claim_saved(self.request)
        return response

    def get_success_url(self):
        candidate = self.request.POST.get(self.redirect_field_name) or self.request.GET.get(
            self.redirect_field_name
        )
        return safe_login_redirect_url(self.request, self.request.user, candidate)


@require_http_methods(["GET", "POST"])
def signup(request):
    if request.method == "POST":
        form = LegacySignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            claim_saved(request)
            next_url = request.POST.get("next") or request.GET.get("next")
            return redirect(safe_login_redirect_url(request, user, next_url))
        return render(
            request,
            "learning/signup_student.html",
            {"form": form, "next": request.POST.get("next", "")},
        )
    return render(
        request,
        "learning/signup.html",
        {"next": request.GET.get("next", "")},
    )


@require_http_methods(["GET", "POST"])
def signup_student(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")
    form = StudentRegistrationForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        claim_saved(request)
        messages.success(request, "Student account created. Welcome to MEDVED.")
        return redirect(safe_login_redirect_url(request, user, next_url))
    return render(
        request,
        "learning/signup_student.html",
        {"form": form, "next": next_url},
    )


@require_http_methods(["GET", "POST"])
def signup_faculty(request):
    next_url = request.POST.get("next") or request.GET.get("next", "")
    form = FacultyRegistrationForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        claim_saved(request)
        messages.info(
            request,
            "Account created and faculty request submitted. You have full learner access while an administrator reviews your request.",
        )
        return redirect(safe_login_redirect_url(request, user, next_url))
    return render(
        request,
        "learning/signup_faculty.html",
        {"form": form, "next": next_url},
    )


@login_required
@require_http_methods(["GET", "POST"])
def account_profile(request):
    profile = ensure_profile(request.user)
    initial = {
        "study_period": profile.study_period,
        "curriculum_edition": profile.curriculum_edition_id,
        "current_phase": profile.current_phase_id,
        "full_name": profile.full_name or request.user.get_full_name(),
        "email": request.user.email,
        "institution": profile.institution,
        "department": profile.department,
    }
    form = ProfileForm(
        request.POST if request.method == "POST" else None,
        initial=initial,
        user=request.user,
    )
    if form.is_valid():
        posted_ed = "curriculum_edition" in request.POST
        posted_ph = "current_phase" in request.POST
        eff_ed = (
            form.cleaned_data["curriculum_edition"]
            if posted_ed
            else profile.curriculum_edition
        )
        eff_ph = (
            form.cleaned_data["current_phase"]
            if posted_ph
            else profile.current_phase
        )
        if eff_ph and (not eff_ed or eff_ph.edition_id != eff_ed.pk):
            form.add_error(
                "current_phase",
                "Selected phase must belong to the selected curriculum edition.",
            )
    if form.is_valid():
        full_name = form.cleaned_data["full_name"].strip()
        first, last = _split_name(full_name)
        with transaction.atomic():
            request.user.first_name = first
            request.user.last_name = last
            request.user.email = form.cleaned_data["email"]
            request.user.save(update_fields=["first_name", "last_name", "email"])
            profile.full_name = full_name
            update_fields = ["full_name", "institution", "department", "updated"]
            if "study_period" in request.POST:
                profile.study_period = form.cleaned_data["study_period"]
                update_fields.append("study_period")
            if "curriculum_edition" in request.POST:
                profile.curriculum_edition = form.cleaned_data["curriculum_edition"]
                update_fields.append("curriculum_edition")
            if "current_phase" in request.POST:
                profile.current_phase = form.cleaned_data["current_phase"]
                update_fields.append("current_phase")
            profile.institution = form.cleaned_data["institution"].strip()
            profile.department = form.cleaned_data["department"].strip()
            profile.save(update_fields=update_fields)
        messages.success(request, "Profile updated.")
        return redirect("account_profile")
    latest_app = request.user.faculty_applications.first()
    return render(
        request,
        "learning/account_profile.html",
        {
            "form": form,
            "profile": profile,
            "latest_application": latest_app,
            "is_faculty": is_faculty_user(request.user),
        },
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_apply(request):
    profile = ensure_profile(request.user)
    latest_app = request.user.faculty_applications.first()
    pending_app = request.user.faculty_applications.filter(
        status=FacultyApplication.STATUS_PENDING
    ).first()
    approved = is_faculty_user(request.user)

    form = FacultyApplyForm(
        request.POST if request.method == "POST" else None,
        initial={
            "institution": profile.institution,
            "department": profile.department,
        },
    )
    if request.method == "POST":
        if approved:
            messages.info(request, "Your account already has faculty access.")
            return redirect("faculty_dashboard")
        if pending_app:
            messages.warning(
                request,
                "You already have a pending faculty application under review.",
            )
            return redirect("faculty_apply")
        if form.is_valid():
            institution = form.cleaned_data["institution"].strip()
            department = form.cleaned_data["department"].strip()
            rationale = form.cleaned_data["rationale"].strip()
            try:
                with transaction.atomic():
                    profile.institution = institution
                    profile.department = department
                    profile.save(
                        update_fields=["institution", "department", "updated"]
                    )
                    FacultyApplication.objects.create(
                        applicant=request.user,
                        institution=institution,
                        department=department,
                        rationale=rationale,
                        status=FacultyApplication.STATUS_PENDING,
                    )
                    RoleAuditEntry.objects.create(
                        target=request.user,
                        actor=request.user,
                        action="submitted",
                        note=f"{institution} / {department}",
                    )
                messages.success(
                    request,
                    "Faculty application submitted. An administrator will review your request.",
                )
                return redirect("faculty_apply")
            except IntegrityError:
                messages.warning(
                    request,
                    "You already have a pending faculty application under review.",
                )
                return redirect("faculty_apply")

    return render(
        request,
        "learning/faculty_apply.html",
        {
            "form": form,
            "latest_application": latest_app,
            "pending_application": pending_app,
            "approved_faculty": approved,
            "applications": request.user.faculty_applications.all()[:10],
        },
    )
