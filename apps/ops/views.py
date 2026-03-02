from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from .models import BackupJob, SystemHealthSnapshot


class HealthDashboardView(LoginRequiredMixin, ListView):
    model = SystemHealthSnapshot
    template_name = "ops/health.html"

    def get_queryset(self):
        return SystemHealthSnapshot.objects.order_by("-created_at")[:20]


class BackupJobListView(LoginRequiredMixin, ListView):
    model = BackupJob
    template_name = "ops/backups.html"
