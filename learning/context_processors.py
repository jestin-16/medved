from .models import FacultyApplication
from .roles import display_name, is_admin_user, is_faculty_user


def role_context(request):
    user = getattr(request, "user", None)
    if not user or not user.is_authenticated:
        return {
            "is_faculty": False,
            "is_admin": False,
            "user_display_name": "",
            "user_role_label": "Guest",
        }
    admin = is_admin_user(user)
    faculty = admin or is_faculty_user(user)
    if admin:
        label = "Administrator"
    elif faculty:
        label = "Faculty"
    else:
        latest = user.faculty_applications.first()
        label = (
            "Student (Faculty pending)"
            if latest and latest.status == FacultyApplication.STATUS_PENDING
            else "Student"
        )
    return {
        "is_faculty": faculty,
        "is_admin": admin,
        "user_display_name": display_name(user),
        "user_role_label": label,
    }
