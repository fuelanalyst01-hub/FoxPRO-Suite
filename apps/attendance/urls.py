from django.urls import path

from .views import AttendanceCheckInView, AttendanceCheckOutView, AttendanceListView

app_name = "attendance"

urlpatterns = [
    path("", AttendanceListView.as_view(), name="list"),
    path("check-in/", AttendanceCheckInView.as_view(), name="check_in"),
    path("check-out/<int:pk>/", AttendanceCheckOutView.as_view(), name="check_out"),
]
