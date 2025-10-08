from django.urls import path
from .views import get_users
from .ussd import handle_registration 

app_name = 'fuelflash'  

urlpatterns = [
    path('ussd/callback/', handle_registration, name='handle_registration'),
    path('users/', get_users, name='get_users'),
]