from django.db import models

# Create your models here.
Fuel={
    ('Diesel','Diesal'),
    ('Petrol','Petrol'),
    ('CNG','CNG'),
}

class FuelModel(models.Model):
    fuel_name = models.CharField(max_length=100,choices=Fuel)

    def __str__(self):
        return self.fuel_name
    
Car={
    ('suv','suv'),
    ('toyata','toyata'),
    ('creta','creta'),
}

class CarModel(models.Model):
    car_name=models.CharField(max_length=100,choices=Car)
    fuel_name = models.ManyToManyField(FuelModel)

    def __str__(self):
        return self.car_name