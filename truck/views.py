from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.shortcuts import get_object_or_404
from .models import TruckOwner, TruckDriver, Truck
from .serializers import TruckOwnerSerializer, TruckDriverSerializer, TruckSerializer


# ---------- Permissions ----------
class IsAdminOrSuperAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_type in ['admin', 'superadmin']


# =====================================================
#               TRUCK OWNER CRUD
# =====================================================
class TruckOwnerListCreateAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        owners = TruckOwner.objects.all().order_by('-id')
        serializer = TruckOwnerSerializer(owners, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TruckOwnerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Truck owner created", "data": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TruckOwnerDetailAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request, pk):
        owner = get_object_or_404(TruckOwner, pk=pk)
        serializer = TruckOwnerSerializer(owner)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        owner = get_object_or_404(TruckOwner, pk=pk)
        serializer = TruckOwnerSerializer(owner, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Truck owner updated", "data": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        owner = get_object_or_404(TruckOwner, pk=pk)
        owner.delete()
        return Response({"message": "Truck owner deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
#               TRUCK DRIVER CRUD
# =====================================================
class TruckDriverListCreateAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        drivers = TruckDriver.objects.all().order_by('-id')
        serializer = TruckDriverSerializer(drivers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TruckDriverSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Truck driver created", "data": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TruckDriverDetailAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request, pk):
        driver = get_object_or_404(TruckDriver, pk=pk)
        serializer = TruckDriverSerializer(driver)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        driver = get_object_or_404(TruckDriver, pk=pk)
        serializer = TruckDriverSerializer(driver, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Truck driver updated", "data": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        driver = get_object_or_404(TruckDriver, pk=pk)
        driver.delete()
        return Response({"message": "Truck driver deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
#               TRUCK CRUD
# =====================================================
class TruckListCreateAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        trucks = Truck.objects.select_related('owner', 'driver').all().order_by('-id')
        serializer = TruckSerializer(trucks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TruckSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Truck created", "data": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TruckDetailAPI(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request, pk):
        truck = get_object_or_404(Truck.objects.select_related('owner', 'driver'), pk=pk)
        serializer = TruckSerializer(truck)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        truck = get_object_or_404(Truck, pk=pk)

        # Simple field updates
        truck.truck_number = request.data.get('truck_number', truck.truck_number)
        truck.loading_weight = request.data.get('loading_weight', truck.loading_weight)
        truck.truck_type = request.data.get('truck_type', truck.truck_type)
        truck.insurance_expiry_date = request.data.get('insurance_expiry_date', truck.insurance_expiry_date)
        truck.puc_expiry_date = request.data.get('puc_expiry_date', truck.puc_expiry_date)
        truck.fitness_expiry_date = request.data.get('fitness_expiry_date', truck.fitness_expiry_date)
        truck.tax_expiry_date = request.data.get('tax_expiry_date', truck.tax_expiry_date)
        truck.permit_expiry_date = request.data.get('permit_expiry_date', truck.permit_expiry_date)
        truck.next_service_due_date = request.data.get('next_service_due_date', truck.next_service_due_date)

        # Foreign keys
        owner_id = request.data.get('owner')
        driver_id = request.data.get('driver')
        if owner_id:
            truck.owner_id = owner_id
        else:
            truck.owner = None

        if driver_id:
            truck.driver_id = driver_id
        else:
            truck.driver = None

        # Handle RC image upload (optional)
        if 'rc_image' in request.FILES:
            truck.rc_image = request.FILES['rc_image']

        truck.save()

        serializer = TruckSerializer(truck)
        return Response({"message": "Truck updated", "data": serializer.data}, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        truck = get_object_or_404(Truck, pk=pk)
        truck.delete()
        return Response({"message": "Truck deleted"}, status=status.HTTP_204_NO_CONTENT)


class LoggedUserTruck(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user

        # Check if user is a truck owner
        if hasattr(user, 'truck_owner_profile'):
            owner = user.truck_owner_profile
            trucks = Truck.objects.filter(owner=owner)
            serializer = TruckSerializer(trucks, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({"detail": "You are not a truck owner or no profile found."}, status=status.HTTP_403_FORBIDDEN)
        