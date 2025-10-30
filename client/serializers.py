from rest_framework import serializers
from .models import ConsignorConsignee, AgentDetails, BrokerDetails

class ConsignorConsigneeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsignorConsignee
        fields = '__all__'


class AgentDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgentDetails
        fields = '__all__'


class BrokerDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrokerDetails
        fields = '__all__'
