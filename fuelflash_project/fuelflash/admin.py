from django.contrib import admin
from .models import User, USSDSession, FuelPrice, SMSLog

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'name', 'phone_number', 'status', 'created_at')
    search_fields = ('name', 'phone_number')

@admin.register(USSDSession)
class USSDSessionAdmin(admin.ModelAdmin):
    list_display = ('session_id', 'phone_number')

@admin.register(FuelPrice)
class FuelPriceAdmin(admin.ModelAdmin):
    list_display = ('fuel_type', 'price', 'created_at', 'updated_at')
    search_fields = ('fuel_type',)

@admin.register(SMSLog)
class SMSLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'price', 'message_body', 'sent_at', 'status')
    search_fields = ('user__name', 'user__phone_number', 'message_body')