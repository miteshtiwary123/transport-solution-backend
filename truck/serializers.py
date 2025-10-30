from rest_framework import serializers
from .models import TruckOwner, TruckDriver, Truck


class TruckOwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = TruckOwner
        fields = '__all__'


class TruckDriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = TruckDriver
        fields = '__all__'


class TruckSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.name', read_only=True)
    driver_name = serializers.CharField(source='driver.name', read_only=True)

    class Meta:
        model = Truck
        fields = [
            "id",
            "truck_number",
            "loading_weight",
            "truck_type",
            "rc_image",
            "insurance_expiry_date",
            "puc_expiry_date",
            "fitness_expiry_date",
            "tax_expiry_date",
            "permit_expiry_date",
            "next_service_due_date",
            "owner",
            "driver",
            "owner_name",
            "driver_name",
        ]