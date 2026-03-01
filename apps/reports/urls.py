from django.urls import path

from .views import ReportsHomeView

app_name = "reports"
urlpatterns = [path("", ReportsHomeView.as_view(), name="home")]
