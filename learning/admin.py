from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.core.exceptions import ValidationError

from .models import (
    AssetAttribution,
    Course,
    CourseResource,
    FacultyApplication,
    Lesson,
    Question,
    RoleAuditEntry,
    Simulation,
    SimulationChoice,
    SimulationStep,
    TutorSession,
    UserProfile,
)
from .roles import last_active_admin_guard

admin.site.site_header = "MEDVED administration"

User = get_user_model()
if admin.site.is_registered(User):
    admin.site.unregister(User)


@admin.register(User)
class MedvedUserAdmin(BaseUserAdmin):
    def save_model(self, request, obj, form, change):
        if change:
            err = last_active_admin_guard(obj, obj.is_active, obj.is_superuser)
            if err:
                raise ValidationError(err)
        super().save_model(request, obj, form, change)

    def delete_model(self, request, obj):
        err = last_active_admin_guard(obj, False, False)
        if err:
            raise ValidationError(err)
        super().delete_model(request, obj)

    def delete_queryset(self, request, queryset):
        remaining_admins = (
            User.objects.filter(is_active=True, is_superuser=True)
            .exclude(pk__in=queryset.values_list("pk", flat=True))
            .exists()
        )
        if not remaining_admins and queryset.filter(is_active=True, is_superuser=True).exists():
            raise ValidationError("Cannot delete the last active administrator.")
        super().delete_queryset(request, queryset)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "full_name", "institution", "department", "updated")
    search_fields = ("user__username", "full_name", "institution", "department")


@admin.register(FacultyApplication)
class FacultyApplicationAdmin(admin.ModelAdmin):
    list_display = ("applicant", "institution", "department", "status", "reviewed_by", "reviewed_at")
    list_filter = ("status",)
    search_fields = ("applicant__username", "institution", "department")


@admin.register(RoleAuditEntry)
class RoleAuditEntryAdmin(admin.ModelAdmin):
    list_display = ("created", "target", "action", "actor", "note")
    list_filter = ("action",)
    readonly_fields = ("created", "target", "actor", "action", "note")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "discipline", "subject", "instructor", "open_enrolment")
    list_filter = ("discipline", "open_enrolment")
    filter_horizontal = ("students",)

    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    has_add_permission = has_change_permission = has_delete_permission = (
        has_view_permission
    )


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 0


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "published", "public_sample")
    inlines = (QuestionInline,)

    def get_queryset(self, request):
        lessons = super().get_queryset(request)
        if not request.user.is_superuser:
            lessons = lessons.filter(course__instructor=request.user)
        return lessons

    def get_readonly_fields(self, request, obj=None):
        fields = [] if request.user.is_superuser else ["public_sample"]
        if obj:
            fields.append("course")
        return fields

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "course" and not request.user.is_superuser:
            kwargs["queryset"] = request.user.teaching.all()
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(CourseResource)
class CourseResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "lesson", "resource_type", "visibility", "atlas_topic", "approved_for_ai")
    list_filter = ("resource_type", "visibility", "approved_for_ai")


class SimulationStepInline(admin.StackedInline):
    model = SimulationStep
    extra = 0


@admin.register(Simulation)
class SimulationAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "discipline", "mode", "published", "is_archived", "public_sample")
    list_filter = ("discipline", "mode", "published", "is_archived")
    inlines = (SimulationStepInline,)


@admin.register(AssetAttribution)
class AssetAttributionAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "asset_type",
        "source_name",
        "licence_code",
        "licence_verified",
        "academic_review_status",
        "consent_required",
        "deidentification_confirmed",
        "verified_by",
        "verified_at",
    )
    list_filter = (
        "asset_type",
        "licence_verified",
        "academic_review_status",
        "consent_required",
        "deidentification_confirmed",
    )
    search_fields = ("title", "source_name", "licence_code", "doi", "storage_path")
    readonly_fields = ("created", "updated")
    actions = None

    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    has_add_permission = has_change_permission = has_delete_permission = (
        has_view_permission
    )


admin.site.register(SimulationChoice)
admin.site.register(TutorSession)
