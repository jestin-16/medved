from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path, reverse_lazy

from learning import study, views
from learning.kerala import kerala_map
from learning.views.curriculum import coverage, organ_study
from learning.views import rubrics, stations

urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz/", views.health_check, name="health_check"),
    path("login/", views.StudentLogin.as_view(), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("", study.home, name="home"),
    path("atlas/", study.atlas, name="atlas"),
    path("library/", study.library, name="library"),
    path("dashboard/faculty/curriculum/", coverage, name="curriculum_coverage"),
    path("library/kerala/anatomy/uterus/", organ_study, name="organ_study"),
    path("library/kerala/anatomy/<slug:slug>/", organ_study, name="organ_study_detail"),
    path("library/kerala/", kerala_map, name="kerala_map"),
    path(
        "library/kerala/<slug:programme>/<int:period>/",
        kerala_map,
        name="kerala_stage",
    ),
    path("signup/", views.signup, name="signup"),
    path("signup/student/", views.signup_student, name="signup_student"),
    path("signup/faculty/", views.signup_faculty, name="signup_faculty"),
    path("account/", views.account_profile, name="account_profile"),
    path("account/faculty-apply/", views.faculty_apply, name="faculty_apply"),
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
    path("practice/sets/", views.practice_sets, name="practice_sets"),
    path("practice/sets/<int:pk>/", views.practice_set_take, name="practice_set_take"),
    path("dashboard/student/competencies/", views.competency_bookmarks, name="competency_bookmarks"),
    path(
        "dashboard/student/competencies/<int:competency_pk>/bookmark/",
        views.competency_bookmark_toggle,
        name="competency_bookmark_toggle",
    ),
    path("dashboard/student/revision/", views.revision_queue, name="revision_queue"),
    path("dashboard/student/stations/", stations.student_stations_list, name="student_stations_list"),
    path("lessons/<int:pk>/assignment/", rubrics.lesson_rubric, name="lesson_rubric"),
    path("dashboard/faculty/lessons/<int:pk>/assignment/", rubrics.faculty_rubric, name="faculty_lesson_rubric"),
    path("dashboard/faculty/lessons/<int:pk>/assignment/<int:submission_id>/", rubrics.review_rubric, name="faculty_lesson_review"),
    path("lessons/<int:pk>/stations/", stations.lesson_stations, name="lesson_stations"),
    path("stations/<int:station_id>/start/", stations.station_start, name="station_start"),
    path("stations/attempts/<int:attempt_id>/", stations.station_attempt, name="station_attempt"),
    path("stations/attempts/<int:attempt_id>/finish/", stations.station_finish, name="station_finish"),
    path("stations/attempts/<int:attempt_id>/self-assess/", stations.station_self_assess, name="station_self_assess"),
    path("stations/attempts/<int:attempt_id>/result/", stations.station_result, name="station_result"),
    path("stations/versions/<int:version_id>/image/", stations.station_version_image, name="station_version_image"),
    path("dashboard/faculty/lessons/<int:pk>/stations/", stations.faculty_lesson_stations, name="faculty_lesson_stations"),
    path("dashboard/faculty/stations/reviews/", stations.faculty_station_reviews_queue, name="faculty_station_reviews_queue"),
    path("dashboard/faculty/lessons/<int:pk>/stations/<int:station_id>/edit/", stations.faculty_station_edit, name="faculty_station_edit"),
    path("dashboard/faculty/lessons/<int:pk>/stations/<int:station_id>/preview/", stations.faculty_station_preview, name="faculty_station_preview"),
    path("dashboard/faculty/lessons/<int:pk>/stations/<int:station_id>/attempts/<int:attempt_id>/review/", stations.faculty_station_review, name="faculty_station_review"),
    path("questions/<int:pk>/image/", views.question_image, name="question_image"),
    path("courses/<int:pk>/enrol/", views.enrol, name="enrol"),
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
        views.faculty_resources,
        name="faculty_resources",
    ),
    path(
        "dashboard/faculty/resources/<int:pk>/edit/",
        views.faculty_resource_edit,
        name="faculty_resource_edit",
    ),
    path(
        "dashboard/faculty/resources/<int:pk>/delete/",
        views.faculty_resource_delete,
        name="faculty_resource_delete",
    ),
    path(
        "api/faculty/lessons/",
        views.faculty_resource_lessons_api,
        name="faculty_resource_lessons_api",
    ),
    path(
        "dashboard/faculty/simulations/new/",
        views.faculty_simulation_create,
        name="faculty_simulation_create",
    ),
    path(
        "dashboard/faculty/simulations/<int:pk>/edit/",
        views.faculty_simulation_edit,
        name="faculty_simulation_edit",
    ),
    path(
        "dashboard/faculty/simulations/<int:pk>/archive/",
        views.faculty_simulation_archive,
        name="faculty_simulation_archive",
    ),
    path(
        "dashboard/faculty/simulations/<int:pk>/restore/",
        views.faculty_simulation_restore,
        name="faculty_simulation_restore",
    ),
    path(
        "dashboard/faculty/simulations/<int:pk>/delete/",
        views.faculty_simulation_delete,
        name="faculty_simulation_delete",
    ),
    path(
        "dashboard/faculty/simulations/steps/<int:pk>/edit/",
        views.faculty_simulation_step_edit,
        name="faculty_simulation_step_edit",
    ),
    path(
        "dashboard/faculty/simulations/steps/<int:pk>/delete/",
        views.faculty_simulation_step_delete,
        name="faculty_simulation_step_delete",
    ),
    path(
        "dashboard/faculty/simulations/choices/<int:pk>/edit/",
        views.faculty_simulation_choice_edit,
        name="faculty_simulation_choice_edit",
    ),
    path(
        "dashboard/faculty/simulations/choices/<int:pk>/delete/",
        views.faculty_simulation_choice_delete,
        name="faculty_simulation_choice_delete",
    ),
    path(
        "dashboard/faculty/analytics/",
        views.faculty_analytics,
        name="faculty_analytics",
    ),
    path("simulations/", views.simulations, name="simulations"),
    path("simulations/<int:pk>/", views.simulation_detail, name="simulation_detail"),
    path("simulations/<int:pk>/play/", views.simulation_play, name="simulation_play"),
    path(
        "simulations/attempts/<int:pk>/",
        views.simulation_attempt_detail,
        name="simulation_attempt_detail",
    ),
    path("assistant/", views.assistant_view, name="assistant"),
    path(
        "assistant/save-question/",
        views.assistant_save_question,
        name="assistant_save_question",
    ),
    path(
        "api/atlas/resources/",
        views.atlas_resources_api,
        name="atlas_resources_api",
    ),
    path(
        "resources/<int:pk>/download/",
        views.resource_download,
        name="resource_download",
    ),
    path("manifest.webmanifest", views.pwa_manifest, name="pwa_manifest"),
    path("sw.js", views.service_worker, name="service_worker"),
    path("offline/", views.offline_view, name="offline"),
    path("api/offline-sync/", views.api_offline_sync, name="api_offline_sync"),
    path("lessons/<int:pk>/", views.lesson, name="lesson"),
    path(
        "lessons/<int:pk>/offline-content/",
        views.lesson_offline_content,
        name="lesson_offline_content",
    ),
    path("lessons/<int:pk>/quiz/", views.quiz, name="quiz"),
    path("results/<int:pk>/", views.result, name="result"),
    path("reports/<int:pk>/", views.report, name="report"),
]
