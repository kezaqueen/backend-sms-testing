from django.db import models

# Create your models here.

class USSDSession(models.Model):
    session_id = models.CharField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=15)
    data = models.JSONField(default=dict)
    class Meta:
        db_table = 'ussd_app_ussdsession'

class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=30)
    status = models.CharField(max_length=30,default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class FuelPrice(models.Model):
    price_id = models.AutoField(primary_key=True)
    fuel_type = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.fuel_type} @ {self.price}"

class SMSLog(models.Model):
    log_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    price = models.ForeignKey(FuelPrice, on_delete=models.CASCADE, null=True, blank=True) 
    message_body = models.TextField()
    sent_at = models.DateTimeField()
    status = models.CharField(max_length=30)

    def __str__(self):
        return f"SMS to {self.user.phone_number} about {self.price.fuel_type if self.price else 'N/A'}"