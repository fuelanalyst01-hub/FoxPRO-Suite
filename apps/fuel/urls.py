from django.urls import path

from .views import FuelEntryCreateView, FuelEntryListView

app_name = "fuel"

urlpatterns = [
    path("", FuelEntryListView.as_view(), name="list"),
    path("new/", FuelEntryCreateView.as_view(), name="create"),
]
