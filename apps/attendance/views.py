from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import FormView, ListView

from .forms import AttendanceCheckInForm, AttendanceCheckOutForm
from .models import AttendanceRecord


class AttendanceListView(LoginRequiredMixin, ListView):
    model = AttendanceRecord
    template_name = "attendance/list.html"

    def get_queryset(self):
        user = self.request.user
        qs = AttendanceRecord.objects.active().order_by("-check_in_time_utc")
        if user.role == user.ROLE_EMPLOYEE:
            return qs.filter(employee=user)
        if user.role == user.ROLE_SUPERVISOR:
            return qs.filter(site__supervisors__supervisor=user)
        return qs


class AttendanceCheckInView(LoginRequiredMixin, FormView):
    template_name = "attendance/checkin.html"
    form_class = AttendanceCheckInForm
    success_url = reverse_lazy("attendance:list")

    def form_valid(self, form):
        AttendanceRecord.objects.active().filter(
            employee=self.request.user,
            office=form.cleaned_data["office"],
            status=AttendanceRecord.STATUS_OPEN,
        ).update(status=AttendanceRecord.STATUS_AUTO_CLOSED, auto_closed_reason="Auto-closed by next check-in")
        record = form.save(commit=False)
        record.employee = self.request.user
        record.check_in_ip = self.request.META.get("REMOTE_ADDR")
        record.device_info = self.request.META.get("HTTP_USER_AGENT", "")[:255]
        record.save()
        return super().form_valid(form)


class AttendanceCheckOutView(LoginRequiredMixin, FormView):
    template_name = "attendance/checkout.html"
    form_class = AttendanceCheckOutForm
    success_url = reverse_lazy("attendance:list")

    def dispatch(self, request, *args, **kwargs):
        self.record = get_object_or_404(AttendanceRecord, pk=kwargs["pk"], employee=request.user)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        record = self.record
        for field, value in form.cleaned_data.items():
            setattr(record, field, value)
        record.check_out_ip = self.request.META.get("REMOTE_ADDR")
        record.status = AttendanceRecord.STATUS_CLOSED
        record.save()
        return redirect(self.success_url)
