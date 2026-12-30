from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path, reverse_lazy

from learning import modules_views, study, views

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
    path(
        "dashboard/faculty/resources/",
        modules_views.faculty_resources,
        name="faculty_resources",
    ),
    path(
        "dashboard/faculty/resources/<int:pk>/edit/",
        modules_views.faculty_resource_edit,
        name="faculty_resource_edit",
    ),
    path(
        "dashboard/faculty/resources/<int:pk>/delete/",
        modules_views.faculty_resource_delete,
        name="faculty_resource_delete",
    ),
    path(
        "dashboard/faculty/simulations/new/",
        modules_views.faculty_simulation_create,
        name="faculty_simulation_create",
    ),
    path(
        "dashboard/faculty/simulations/<int:pk>/edit/",
        modules_views.faculty_simulation_edit,
        name="faculty_simulation_edit",
    ),
    path(
        "dashboard/faculty/simulations/<int:pk>/delete/",
        modules_views.faculty_simulation_delete,
        name="faculty_simulation_delete",
    ),
    path(
        "dashboard/faculty/simulations/steps/<int:pk>/edit/",
        modules_views.faculty_simulation_step_edit,
        name="faculty_simulation_step_edit",
    ),
    path(
        "dashboard/faculty/simulations/steps/<int:pk>/delete/",
        modules_views.faculty_simulation_step_delete,
        name="faculty_simulation_step_delete",
    ),
    path(
        "dashboard/faculty/simulations/choices/<int:pk>/edit/",
        modules_views.faculty_simulation_choice_edit,
        name="faculty_simulation_choice_edit",
    ),
    path(
        "dashboard/faculty/simulations/choices/<int:pk>/delete/",
        modules_views.faculty_simulation_choice_delete,
        name="faculty_simulation_choice_delete",
    ),
    path(
        "dashboard/faculty/analytics/",
        modules_views.faculty_analytics,
        name="faculty_analytics",
    ),
    path("simulations/", modules_views.simulations, name="simulations"),
    path("simulations/<int:pk>/", modules_views.simulation_detail, name="simulation_detail"),
    path("simulations/<int:pk>/play/", modules_views.simulation_play, name="simulation_play"),
    path(
        "simulations/attempts/<int:pk>/",
        modules_views.simulation_attempt_detail,
        name="simulation_attempt_detail",
    ),
    path("assistant/", modules_views.assistant_view, name="assistant"),
    path(
        "assistant/save-question/",
        modules_views.assistant_save_question,
        name="assistant_save_question",
    ),
    path(
        "api/atlas/resources/",
        modules_views.atlas_resources_api,
        name="atlas_resources_api",
    ),
    path(
        "resources/<int:pk>/download/",
        modules_views.resource_download,
        name="resource_download",
    ),
    path("manifest.webmanifest", modules_views.pwa_manifest, name="pwa_manifest"),
    path("sw.js", modules_views.service_worker, name="service_worker"),
    path("offline/", modules_views.offline_view, name="offline"),
    path("api/offline-sync/", modules_views.api_offline_sync, name="api_offline_sync"),
    path("lessons/<int:pk>/", views.lesson, name="lesson"),
    path("lessons/<int:pk>/quiz/", views.quiz, name="quiz"),
    path("results/<int:pk>/", views.result, name="result"),
    path("reports/<int:pk>/", views.report, name="report"),
]
