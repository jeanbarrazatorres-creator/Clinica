from django.db import models
from User.models import User 

class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE, related_name = 'doctor')
    especialidad = models.CharField(max_length = 100)
    telefono = models.CharField(max_length = 20, unique = True)
    licencia = models.CharField(max_length = 50, unique = True)
    contratacion = models.DateField(auto_now_add = True)

    def __str__(self):
        return self.user.get_full_name()