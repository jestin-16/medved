from .roles import display_name, is_admin_user, is_faculty_user, user_role_label


def role_context(request):
    user = getattr(request, "user", None)
    if not user or not user.is_authenticated:
        return {
            "is_faculty": False,
            "is_admin": False,
            "user_display_name": "",
            "user_role_label": "Guest",
        }
    return {
        "is_faculty": is_faculty_user(user),
        "is_admin": is_admin_user(user),
        "user_display_name": display_name(user),
        "user_role_label": user_role_label(user),
    }
