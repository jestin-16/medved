from django.contrib import admin

from .models import Course, Lesson, Question

admin.site.site_header = "MEDVED administration"


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor")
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
