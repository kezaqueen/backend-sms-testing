"""
URL configuration for fuelflash_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""



from fuelflash.ussd import handle_registration  
from django.contrib import admin
from django.urls import path, include
from fuelflash.views import get_users
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/fuelflash/', include('fuelflash.urls')), 
    path('api/users/', get_users, name='get_users_direct'),
    path('api/fuelflash/ussd/callback/', handle_registration, name='handle_registration'),
]