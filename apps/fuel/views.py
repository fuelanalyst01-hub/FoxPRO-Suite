from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .forms import FuelEntryForm
from .models import FuelEntry


class FuelEntryListView(LoginRequiredMixin, ListView):
    model = FuelEntry
    template_name = "fuel/list.html"

    def get_queryset(self):
        user = self.request.user
        qs = FuelEntry.objects.active().select_related("site")
        if user.role == user.ROLE_SUPERVISOR:
            qs = qs.filter(site__supervisors__supervisor=user)
        elif user.role == user.ROLE_EMPLOYEE:
            qs = qs.none()
        return qs


class FuelEntryCreateView(LoginRequiredMixin, CreateView):
    model = FuelEntry
    form_class = FuelEntryForm
    template_name = "fuel/form.html"
    success_url = reverse_lazy("fuel:list")

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
