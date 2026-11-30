from django.urls import path

from .views import A_student, All_students

urlpatterns = [
    path("students/", All_students.as_view(), name="all_students"),
    path("students/<int:id>/", A_student.as_view(), name="a_student"),
]
