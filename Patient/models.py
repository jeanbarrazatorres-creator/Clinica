from django.db import models
from User.models import User 

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE, related_name = "patient")
    rut = models.CharField()
    telefono = models.CharField(unique = True)

    def __str__(self):
        return self.user.get_full_name
