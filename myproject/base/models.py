from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Flight(models.Model):
    flight_number = models.IntegerField()
    flight_name = models.CharField(max_length = 50)
    source = models.CharField(max_length = 50)
    destination = models.CharField(max_length = 50)
    # arrival_time = models.TimeField()
    departure_time = models.TimeField()
    price = models.IntegerField()
    date = models.DateField()

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight,on_delete=models.CASCADE)

    name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    aadhar = models.CharField(max_length=12)
    age = models.IntegerField()
    seat_class = models.CharField(max_length=50)
    seat_number = models.CharField(max_length=10)
