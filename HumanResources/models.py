from django.db import models
from User.models import User 


class RRHH(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE, related_name = "rrhh")
    telefono  = models.CharField(max_length = 20, unique = True)
    contracion = models.DateField(auto_now_add = True)

    def __str__(self):
        return self.user.get_full_name()