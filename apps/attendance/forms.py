from django import forms

from .models import AttendanceRecord


class AttendanceCheckInForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = [
            "office",
            "site",
            "check_in_time_utc",
            "check_in_video_path",
            "check_in_lat",
            "check_in_lng",
            "check_in_accuracy_m",
        ]


class AttendanceCheckOutForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = [
            "check_out_time_utc",
            "check_out_video_path",
            "check_out_lat",
            "check_out_lng",
            "check_out_accuracy_m",
        ]
