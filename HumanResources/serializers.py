from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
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

class LoginRRHHSerializer(TokenObtainPairSerializer):

    username_field = "email"
    first_name = serializers.CharField()

    def validate(self, attrs):

        data = super().validate(attrs)

        if self.user.first_name != attrs["first_name"]:
            raise serializers.ValidationError("El nombre es incorrecto ")

        if self.user.rol != "rrhh":
            raise serializers.ValidationError("No eres de recursos humanos")

        data["RRHH"] = self.user.get_full_name()
        return data 

class ProfileRRHHSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(source = "user.first_name", read_only = True)
    last_name = serializers.CharField(source = "user.last_name", read_only = True)
    email = serializers.CharField(source = "user,email", read_only = True)

    class Meta: 
        model = RRHH 
        fields = ["first_name", "last_name", "email", "telefono" "contratacion"]

class UserSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(source = "user.first_name")
    last_name = serializers.CharField(source = "user.last_name")
    email = serializers.CharField(source = "user.email")
    rol = serializers.CharField(source = "user.rol")

    class Meta:

        model = RRHH 
        fields = ["id", "first_name", "last_name", "email", "telefono", "rol", "contratacion" ]

        read_only_fields = ["id", "contratacion", "rol"]

    def update(self, instance, validated_data):

        user_data = validated_data.pop("user", {})

        for key, value in user_data.items():
            setattr(instance.user, key, value)

        instance.user.save()

        for key, value in validated_data.items():
            setattr(instance, key, value)

        instance.save()

        return instance 