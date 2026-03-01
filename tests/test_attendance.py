from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import Office
from apps.attendance.models import AttendanceRecord


class AttendanceValidationTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="emp", password="pass123456A")
        self.office = Office.objects.create(name="Lahore Office", code="LHE")

    def test_checkout_before_checkin_invalid(self):
        video = SimpleUploadedFile("in.mp4", b"x", content_type="video/mp4")
        record = AttendanceRecord(
            employee=self.user,
            office=self.office,
            check_in_time_utc=timezone.now(),
            check_out_time_utc=timezone.now() - timedelta(minutes=1),
            check_in_video_path=video,
            check_in_lat="24.8607",
            check_in_lng="67.0011",
            check_in_accuracy_m=10,
        )
        with self.assertRaises(ValidationError):
            record.full_clean()
