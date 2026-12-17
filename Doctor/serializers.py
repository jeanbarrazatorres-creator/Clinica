from rest_framework import serializers 
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer 
from django.db import transaction
from .models import Doctor
from User.models import User 

User = get_user_model()

class RegisterDoctorSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(write_only = True)
    last_name = serializers.CharField(write_only = True)
    email = serializers.EmailField(write_only = True)
    password = serializers.CharField(write_only = True)
    password2 = serializers.CharField(write_only = True)

    class Meta:
        model = Doctor 
        fields = ["first_name", "last_name", "email", "especialidad", "telefono", "licencia", "contratacion", "password", "password2"]

    def validate_first_name(self, data):
        if len(data) < 2:
            raise serializers.ValidationError("El nombre debe tener al menos 2 caracteres")
        return data 

    def validate_last_name(self, data):
        if len(data) < 2:
            raise serializers.ValidationError("El apellido debe tener al menos 2 caracteres ")
        return data 

    def validate_email(self, data):
        if User.objects.filter(email = data).exists():
            raise serializers.ValidationError("El correo electrónico ya está en uso")
        return data 

    def validate_telefono(self, data):
        if Doctor.objects.filter(telefono = data).exists():
            raise serializers.ValidationError("El número de teléfono ya está en uso")
        return data 
    
    def validate_licencia(self, data):
        if Doctor.objects.filter(licencia = data).exists():
            raise serializers.ValidationError("La licencia ya está en uso")
        return data

    def validate(self, data):
        if data["password"] != data["password2"]:
            raise serializers.ValidationError("Las contraseñas no coinciden")
        return data
    
    @transaction.atomic
    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("password2")

        user = User.objects.create(
            password = password, rol = "doctor", **{key: validated_data.pop(key) for key in ("first_name", "last_name", "email")}
        )
        user.set_password(password)
        user.save()
        doctor = Doctor.objects.create(user = user, **validated_data)
        return doctor 

class LoginDoctorSerializer(TokenObtainPairSerializer):

    username_field = "email"
    first_name = serializers.CharField()

    def validate(self, attrs):

        data = super().validate(attrs)

        if self.user.first_name != attrs["first_name"]:
            raise serializers.ValidationError("El nombre no coincide")
        
        if self.user.rol != "doctor":
            raise serializers.ValidationError("No eres un doctor")
        
        data["Doctor"] = self.user.get_full_name()
        return data 

class ProfileDoctorSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(source = "user.first_name", read_only = True)
    last_name = serializers.CharField(source = "user.last_name", read_only = True)
    email = serializers.EmailField(source = "user.email", read_only = True)

    class Meta:
        model = Doctor 
        fields = ["first_name", "last_name", "email", "especialidad", "telefono", "licencia", "contratacion"]

class UserSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(source = "user.first_name")
    last_name = serializers.CharField(source = "user.last_name")
    email = serializers.CharField(source = "user.email")
    rol = serializers.CharField(source = "user.rol")

    class Meta:
        model = Doctor
        fields = ["id", "first_name", "last_name", "email", "telefono", "rol", "licencia", "coontratacion"]

        read_only_fields = ["id", "licencia", "contratacion"]

    def update(self, instance, validated_data):

        user_data = validated_data.pop("user", {})

        for key, value in user_data.items():
            setattr(instance.user, key, value)

        instance.user.save()

        for key, value in validated_data.items():
            setattr(instance, key, value)

        instance.save()

        return instance 