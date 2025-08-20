from django.urls import path
from .views import DeviceAnalyticsView

urlpatterns = [
    path("devices/", DeviceAnalyticsView.as_view(), name="device-analytics"),
]
