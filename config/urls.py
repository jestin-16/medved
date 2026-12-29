from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path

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
    path("bookmarks/", study.bookmark, name="bookmark"),
    path("practice/", study.practice, name="practice"),
    path("courses/<int:pk>/enrol/", study.enrol, name="enrol"),
    path("courses/", views.courses, name="courses"),
    path("lessons/<int:pk>/", views.lesson, name="lesson"),
    path("lessons/<int:pk>/quiz/", views.quiz, name="quiz"),
    path("results/<int:pk>/", views.result, name="result"),
    path("reports/<int:pk>/", views.report, name="report"),
]
