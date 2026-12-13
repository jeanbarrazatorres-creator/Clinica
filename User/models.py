from django.db import models 
from django.contrib.auth.models import AbstractUser 

from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    username = None
    ROL_CHOICES = [("doctor", "Doctor"), ("paciente", "Paciente"), ("rrhh", "Recurso humanos")]
    rol = models.CharField(max_length = 20, choices = ROL_CHOICES, default = "paciente")
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"