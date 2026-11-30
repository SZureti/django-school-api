from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("student_app.urls")),
    path("api/v1/", include("subject_app.urls")),
]
