from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from devices.models import Device
from devices.serializers import DeviceSerializer


class DeviceAnalyticsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        devices = Device.objects.filter(owner=request.user)
        total_devices = devices.count()
        device_types = devices.values_list("device_type", flat=True)

        analytics_data = {
            "total_devices": total_devices,
            "device_types": list(device_types),
        }
        return Response(analytics_data)
