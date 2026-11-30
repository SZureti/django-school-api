from django.urls import path

from .views import All_students

urlpatterns = [
    path("students/", All_students.as_view(), name="all_students"),
]
