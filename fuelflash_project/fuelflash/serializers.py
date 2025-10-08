from rest_framework import serializers
from .models import User, USSDSession, FuelPrice, SMSLog

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_id', 'name', 'phone_number', 'status', 'created_at']

class USSDSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = USSDSession
        fields = ['session_id', 'phone_number', 'data']

class FuelPriceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FuelPrice
        fields = ['price_id', 'fuel_type', 'price', 'created_at', 'updated_at']

class SMSLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = SMSLog
        fields = ['log_id', 'user', 'price', 'message_body', 'sent_at', 'status']