from django.urls import path

from .views import A_subject, All_subjects

urlpatterns = [
    path("subjects/", All_subjects.as_view(), name="all_subjects"),
    path("subjects/<str:subject>/", A_subject.as_view(), name="a_subject"),
]
