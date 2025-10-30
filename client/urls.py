from django.urls import path
from .views import *

urlpatterns = [
    # ConsignorConsignee
    path('v1/consignor-consignee/', ConsignorConsigneeListCreate.as_view(), name='consignorconsignee-list-create'),
    path('v1/consignor-consignee/<int:pk>/', ConsignorConsigneeDetail.as_view(), name='consignorconsignee-detail'),

    # AgentDetails
    path('v1/agent/', AgentListCreate.as_view(), name='agent-list-create'),
    path('v1/agent/<int:pk>/', AgentDetail.as_view(), name='agent-detail'),

    # BrokerDetails
    path('v1/broker/', BrokerListCreate.as_view(), name='broker-list-create'),
    path('v1/broker/<int:pk>/', BrokerDetail.as_view(), name='broker-detail'),
]
