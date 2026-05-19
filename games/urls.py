from django.urls import path

from .views import level_page

urlpatterns = [
    path("<int:level_id>/", level_page, name="level_page"),
]
