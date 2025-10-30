from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import ConsignorConsignee, AgentDetails, BrokerDetails
from .serializers import ConsignorConsigneeSerializer, AgentDetailsSerializer, BrokerDetailsSerializer


# -------------------- CONSIGNOR-CONSIGNEE --------------------
class ConsignorConsigneeListCreate(APIView):
    def get(self, request):
        consignors = ConsignorConsignee.objects.all()
        serializer = ConsignorConsigneeSerializer(consignors, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ConsignorConsigneeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ConsignorConsigneeDetail(APIView):
    def get(self, request, pk):
        consignor = get_object_or_404(ConsignorConsignee, pk=pk)
        serializer = ConsignorConsigneeSerializer(consignor)
        return Response(serializer.data)

    def put(self, request, pk):
        consignor = get_object_or_404(ConsignorConsignee, pk=pk)
        serializer = ConsignorConsigneeSerializer(consignor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        consignor = get_object_or_404(ConsignorConsignee, pk=pk)
        consignor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# -------------------- AGENT DETAILS --------------------
class AgentListCreate(APIView):
    def get(self, request):
        agents = AgentDetails.objects.all()
        serializer = AgentDetailsSerializer(agents, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AgentDetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AgentDetail(APIView):
    def get(self, request, pk):
        agent = get_object_or_404(AgentDetails, pk=pk)
        serializer = AgentDetailsSerializer(agent)
        return Response(serializer.data)

    def put(self, request, pk):
        agent = get_object_or_404(AgentDetails, pk=pk)
        serializer = AgentDetailsSerializer(agent, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        agent = get_object_or_404(AgentDetails, pk=pk)
        agent.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# -------------------- BROKER DETAILS --------------------
class BrokerListCreate(APIView):
    def get(self, request):
        brokers = BrokerDetails.objects.all()
        serializer = BrokerDetailsSerializer(brokers, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BrokerDetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BrokerDetail(APIView):
    def get(self, request, pk):
        broker = get_object_or_404(BrokerDetails, pk=pk)
        serializer = BrokerDetailsSerializer(broker)
        return Response(serializer.data)

    def put(self, request, pk):
        broker = get_object_or_404(BrokerDetails, pk=pk)
        serializer = BrokerDetailsSerializer(broker, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        broker = get_object_or_404(BrokerDetails, pk=pk)
        broker.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
