from django.urls import path

from .views import health, profile

urlpatterns = [
    path("health/", health, name="api-health"),
    path("profile/", profile, name="api-profile"),
]
