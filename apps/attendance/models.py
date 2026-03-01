from django.core.exceptions import ValidationError
from django.db import models

from apps.accounts.models import Office, Site, SoftDeleteModel, User


class AttendanceRecord(SoftDeleteModel):
    STATUS_OPEN = "open"
    STATUS_CLOSED = "closed"
    STATUS_AUTO_CLOSED = "auto_closed"
    STATUS_FLAGGED = "flagged"
    STATUS_CHOICES = [
        (STATUS_OPEN, "Open"),
        (STATUS_CLOSED, "Closed"),
        (STATUS_AUTO_CLOSED, "Auto Closed"),
        (STATUS_FLAGGED, "Flagged"),
    ]

    employee = models.ForeignKey(User, on_delete=models.PROTECT, related_name="attendance_records")
    office = models.ForeignKey(Office, on_delete=models.PROTECT)
    site = models.ForeignKey(Site, on_delete=models.PROTECT, null=True, blank=True)
    check_in_time_utc = models.DateTimeField()
    check_out_time_utc = models.DateTimeField(null=True, blank=True)
    check_in_video_path = models.FileField(upload_to="attendance/checkins/")
    check_out_video_path = models.FileField(upload_to="attendance/checkouts/", null=True, blank=True)
    check_in_lat = models.DecimalField(max_digits=10, decimal_places=7)
    check_in_lng = models.DecimalField(max_digits=10, decimal_places=7)
    check_in_accuracy_m = models.PositiveIntegerField()
    check_out_lat = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    check_out_lng = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    check_out_accuracy_m = models.PositiveIntegerField(null=True, blank=True)
    check_in_ip = models.GenericIPAddressField(null=True, blank=True)
    check_out_ip = models.GenericIPAddressField(null=True, blank=True)
    device_info = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)
    auto_closed_reason = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "office"],
                condition=models.Q(status="open", is_deleted=False),
                name="uniq_open_attendance_employee_office",
            )
        ]

    def clean(self):
        allowed_ext = (".mp4", ".webm")
        if self.check_in_video_path and not self.check_in_video_path.name.endswith(allowed_ext):
            raise ValidationError({"check_in_video_path": "Only mp4/webm files are allowed."})
        if self.check_out_video_path and not self.check_out_video_path.name.endswith(allowed_ext):
            raise ValidationError({"check_out_video_path": "Only mp4/webm files are allowed."})

        if self.check_out_time_utc and self.check_out_time_utc < self.check_in_time_utc:
            raise ValidationError({"check_out_time_utc": "Check-out cannot be before check-in."})

        if self.check_in_accuracy_m > 100:
            self.status = self.STATUS_FLAGGED

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
