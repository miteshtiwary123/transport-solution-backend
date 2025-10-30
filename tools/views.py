from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from client.models import *
from truck.models import *

User = get_user_model()


class Dashboard(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        data = {
            "users": User.objects.count(),
            "trucks": Truck.objects.count(),
            "drivers": TruckDriver.objects.count(),
            "owners": TruckOwner.objects.count(),
            "agents": AgentDetails.objects.count(),
            "brokers": BrokerDetails.objects.count(),
        }
        return Response(data)