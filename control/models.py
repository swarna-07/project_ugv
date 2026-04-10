from django.db import models

# Create your models here.
class VehicleData(models.Model):
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    battery = models.IntegerField()
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name