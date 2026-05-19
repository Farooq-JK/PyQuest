from django.urls import path

from .api_views import hint_api, run_code_api

urlpatterns = [
    path("levels/<int:level_id>/run/", run_code_api, name="run_code_api"),
    path("levels/<int:level_id>/hint/", hint_api, name="hint_api"),
]
