from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User, USSDSession, FuelPrice, SMSLog
from .serializers import UserSerializer, USSDSessionSerializer, FuelPriceSerializer, SMSLogSerializer


@api_view(['GET'])
def get_users(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class USSDSessionViewSet(viewsets.ModelViewSet):
    queryset = USSDSession.objects.all()
    serializer_class = USSDSessionSerializer

class FuelPriceViewSet(viewsets.ModelViewSet):
    queryset = FuelPrice.objects.all()
    serializer_class = FuelPriceSerializer

class SMSLogViewSet(viewsets.ModelViewSet):
    queryset = SMSLog.objects.all()
    serializer_class = SMSLogSerializer