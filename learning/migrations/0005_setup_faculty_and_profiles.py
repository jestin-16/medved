from django.conf import settings
from django.db import migrations


def setup_faculty_and_profiles(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    User = apps.get_model(*settings.AUTH_USER_MODEL.split("."))
    UserProfile = apps.get_model("learning", "UserProfile")
    Course = apps.get_model("learning", "Course")

    faculty, _ = Group.objects.get_or_create(name="Faculty")
    perms = list(
        Permission.objects.filter(
            content_type__app_label="learning",
            codename__in=[
                "add_lesson",
                "change_lesson",
                "view_lesson",
                "add_question",
                "change_question",
                "view_question",
                "delete_question",
            ],
        )
    )
    if perms:
        faculty.permissions.add(*perms)

    for user in User.objects.all():
        full_name = f"{user.first_name} {user.last_name}".strip()
        UserProfile.objects.get_or_create(
            user=user, defaults={"full_name": full_name}
        )

    instructor_ids = set(
        Course.objects.values_list("instructor_id", flat=True)
    )
    for user in User.objects.filter(is_active=True):
        if user.is_staff and not user.is_superuser:
            user.groups.add(faculty)
        elif user.pk in instructor_ids and not user.is_superuser:
            user.is_staff = True
            user.save(update_fields=["is_staff"])
            user.groups.add(faculty)


class Migration(migrations.Migration):

    dependencies = [
        ("learning", "0004_roleauditentry_userprofile_facultyapplication_and_more"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [
        migrations.RunPython(setup_faculty_and_profiles, migrations.RunPython.noop),
    ]
