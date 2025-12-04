from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", RedirectView.as_view(pattern_name="clinic:login", permanent=False)),
    path("", include("clinic.urls")),
    path("api/", include("clinic.api")),  # api urls + swagger happen inside clinic/api.py
]
