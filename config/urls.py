from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path, reverse_lazy

from learning import study, views

urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "login/",
        study.StudentLogin.as_view(),
        name="login",
    ),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("", study.home, name="home"),
    path("atlas/", study.atlas, name="atlas"),
    path("library/", study.library, name="library"),
    path("signup/", study.signup, name="signup"),
    path("signup/student/", study.signup_student, name="signup_student"),
    path("signup/faculty/", study.signup_faculty, name="signup_faculty"),
    path("account/", study.account_profile, name="account_profile"),
    path("account/faculty-apply/", study.faculty_apply, name="faculty_apply"),
    path(
        "account/password/",
        auth.PasswordChangeView.as_view(
            template_name="learning/password_change.html",
            success_url=reverse_lazy("password_change_done"),
        ),
        name="password_change",
    ),
    path(
        "account/password/done/",
        auth.PasswordChangeDoneView.as_view(
            template_name="learning/password_change_done.html"
        ),
        name="password_change_done",
    ),
    path(
        "password-reset/",
        auth.PasswordResetView.as_view(
            template_name="learning/password_reset.html",
            email_template_name="learning/password_reset_email.txt",
            subject_template_name="learning/password_reset_subject.txt",
            success_url=reverse_lazy("password_reset_done"),
        ),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth.PasswordResetDoneView.as_view(
            template_name="learning/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth.PasswordResetConfirmView.as_view(
            template_name="learning/password_reset_confirm.html",
            success_url=reverse_lazy("password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth.PasswordResetCompleteView.as_view(
            template_name="learning/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
    path("bookmarks/", study.bookmark, name="bookmark"),
    path("practice/", study.practice, name="practice"),
    path("courses/<int:pk>/enrol/", study.enrol, name="enrol"),
    path("courses/", views.courses, name="courses"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/student/", views.student_dashboard, name="student_dashboard"),
    path(
        "dashboard/student/bookmarks/remove/",
        views.student_bookmark_remove,
        name="student_bookmark_remove",
    ),
    path("dashboard/faculty/", views.faculty_dashboard, name="faculty_dashboard"),
    path(
        "dashboard/faculty/lessons/new/",
        views.faculty_lesson_create,
        name="faculty_lesson_create",
    ),
    path(
        "dashboard/faculty/courses/<int:course_pk>/lessons/new/",
        views.faculty_lesson_create,
        name="faculty_course_lesson_create",
    ),
    path(
        "dashboard/faculty/lessons/<int:pk>/edit/",
        views.faculty_lesson_edit,
        name="faculty_lesson_edit",
    ),
    path(
        "dashboard/faculty/lessons/<int:pk>/questions/",
        views.faculty_lesson_questions,
        name="faculty_lesson_questions",
    ),
    path(
        "dashboard/faculty/questions/<int:pk>/edit/",
        views.faculty_question_edit,
        name="faculty_question_edit",
    ),
    path(
        "dashboard/faculty/questions/<int:pk>/delete/",
        views.faculty_question_delete,
        name="faculty_question_delete",
    ),
    path("dashboard/admin/", views.admin_dashboard, name="admin_dashboard"),
    path(
        "dashboard/admin/applications/<int:pk>/decide/",
        views.admin_application_decide,
        name="admin_application_decide",
    ),
    path(
        "dashboard/admin/faculty/<int:user_pk>/revoke/",
        views.admin_faculty_revoke,
        name="admin_faculty_revoke",
    ),
    path(
        "dashboard/admin/users/<int:user_pk>/update/",
        views.admin_user_update,
        name="admin_user_update",
    ),
    path(
        "dashboard/admin/courses/create/",
        views.admin_course_create,
        name="admin_course_create",
    ),
    path(
        "dashboard/admin/courses/<int:pk>/update/",
        views.admin_course_update,
        name="admin_course_update",
    ),
    path(
        "dashboard/admin/courses/<int:pk>/roster/",
        views.admin_course_roster,
        name="admin_course_roster",
    ),
    path(
        "dashboard/admin/lessons/<int:pk>/sample/",
        views.admin_lesson_sample_toggle,
        name="admin_lesson_sample_toggle",
    ),
    path("lessons/<int:pk>/", views.lesson, name="lesson"),
    path("lessons/<int:pk>/quiz/", views.quiz, name="quiz"),
    path("results/<int:pk>/", views.result, name="result"),
    path("reports/<int:pk>/", views.report, name="report"),
]
