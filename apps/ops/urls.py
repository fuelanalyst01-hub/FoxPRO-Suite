from django.urls import path

from .views import BackupJobListView, HealthDashboardView

app_name = "ops"
urlpatterns = [
    path("health/", HealthDashboardView.as_view(), name="health"),
    path("backups/", BackupJobListView.as_view(), name="backups"),
]
