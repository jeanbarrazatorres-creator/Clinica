from django.contrib.auth import get_user_model
from rest_framework import serializers
from django.db import transaction 
from User.models import User 
from .models import RRHH 

User = get_user_model()

class RegisterRRHHSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(write_only = True)
    last_name = serializers.CharField(write_only = True)
    email = serializers.CharField(write_only = True)
    password = serializers.CharField(write_only = True)
    password2 = serializers.CharField(write_only = True)

    class Meta:

        model = RRHH 
        fields = ["first_name", "last_name", "email", "password", "password2", "telefono"]

    def validate_first_name(self, data):
        if len(data) < 2:
            raise serializers.ValidationError("el nombre debe tner mas de dos carracteres")
        return data 
        
    def validate_last_name(self, data):
        if len(data) < 2:
            raise serializers.ValidationError("el apellido debe tner mas de dos carracteres")
        return data

    def validate_email(self, data):
        if User.objects.filter(email = data).exists():
            raise serializers.ValidationError("El correo ya existe")
        return data

    def validate_telefono(self, data):
        if RRHH.objects.filter(telefono = data).exists():
            raise serializers.ValidationError("El numero de telefono ya existe")
        return data 

    def validate(self, data):
        if data["password"] != data["password2"]:
            raise serializers.ValidationError("Las contraseña no coinciden")
        return data 
    @transaction.atomic 

    def create(self, validate_data):

      password = validate_data.pop("password")
      validate_data.pop("password2")

      user = User.objects.create(
        password = password, rol = "rrhh", **{key: validate_data.pop(key) for key in ("first_name", "last_name", "email")}
        )
      user.set_password(password)
      user.save()

      rrhh = RRHH.objects.create(user = user , **validate_data)
      return rrhh 
