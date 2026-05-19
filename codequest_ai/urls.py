from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from accounts.views import RegisterView
from learning import views as learning_views
from ai_tutor.views import tutor_page

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", learning_views.landing, name="landing"),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", learning_views.dashboard, name="dashboard"),
    path("progress/", learning_views.progress, name="progress"),
    path("teacher/", learning_views.teacher_view, name="teacher_view"),
    path("tutor/", tutor_page, name="tutor_page"),
    path("levels/", include("games.urls")),
    path("api/", include("games.api_urls")),
]
