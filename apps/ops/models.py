from django.db import models


class SystemHealthSnapshot(models.Model):
    db_ok = models.BooleanField(default=True)
    media_usage_mb = models.PositiveIntegerField(default=0)
    static_usage_mb = models.PositiveIntegerField(default=0)
    db_usage_mb = models.PositiveIntegerField(default=0)
    scheduler_heartbeat = models.DateTimeField(null=True, blank=True)
    error_rate = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


class BackupJob(models.Model):
    STATUS_CHOICES = [("pending", "Pending"), ("success", "Success"), ("failed", "Failed")]
    backup_path = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    log = models.TextField(blank=True)


class RestoreJob(models.Model):
    STATUS_CHOICES = BackupJob.STATUS_CHOICES
    source_backup = models.ForeignKey(BackupJob, on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    pre_restore_snapshot = models.CharField(max_length=255, blank=True)
