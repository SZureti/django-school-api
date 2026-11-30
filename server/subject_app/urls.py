from django.urls import path

from .views import All_subjects

urlpatterns = [
    path("subjects/", All_subjects.as_view(), name="all_subjects"),
]
