from django.urls import path
from .views import *

urlpatterns = [
    path('v1/dashboard/', Dashboard.as_view(), name='Dashboard-data'),
]