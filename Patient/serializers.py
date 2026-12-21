from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model
from rest_framework import serializers
from django.db import transaction
from User.models import User 
from .models import Patient 

User = get_user_model()

class RegisterPatientSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(write_only = True)
    last_name = serializers.CharField(write_only = True)
    email = serializers.CharField(write_only = True)
    password = serializers.CharField(write_only = True)
    password2 = serializers.CharField(write_only = True)

    class Meta:
        model = Patient
        fields = ["first_name", "last_name", "email", "rut", "telefono", "password", "password2"]

    def validate_first_name(self, data):
        if len(data) < 2:
            raise serializers.ValidationError("El nombre debe de tener mas de dos carracteres")
        return data 

    def validate_last_name(self, data):
        if len(data) < 2:
            raise serializers.ValidationError("El apellido deb de tener mas de dos carateres")
        return data 
    
    def validate_email(self, data):
        if User.objects.filter(email = data).exists():
            raise serializers.ValidationError("Ese correo ya esta en uso")
        return data 

    def validate_rut(self, data):
        if Patient.objects.filter(rut = data).exists():
            raise serializers.ValidationError("El rut ya esta registrado")
        return data 

    def validate_telefono(self, data):
        if Patient.objects.filter(telefono = data).exists():
            raise serializers.ValidationError("El telefono ya fue ocupado")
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
            rol = "patient", **{key : validated_data.pop(key) for key in ("first_name" , "last_name", "email")}
        )

        user.set_password(password)
        user.save()

        patient = Patient.objects.create(
            user = user , **validated_data
        )    

        return patient 

class ProfilePatientSerializer(serializers.ModelSerializer):

    first_name = serializers.CharField(source = "user.first_name", read_only = True)
    last_name = serializers.CharField(source = "user.last_name", read_only = True)
    email = serializers.CharField(source = "user.email", read_only = True)

    class Meta: 
        model = Patient 
        fields = ["first_name", "last_name", "email", "rut", "telefono"]

class LoginPatientSerializer(TokenObtainPairSerializer):

    username_field = "email"
    first_name = serializers.CharField()

    def validate(self, attrs):

        data = super().validate(attrs)

        if self.user.first_name != attrs["first_name"]:
            raise serializers.ValidationError("El nombre no coincide")

        if self.user.rol != "patient":
            raise serializers.ValidationError("no eres un paciente")

        data["Patient"] = self.user.get_full_name()

        return data 

class UserSeriliazer(serializers.ModelSerializer):

    first_name = serializers.CharField(source = "user.first_name")
    last_name = serializers.CharField(source = "user.last_name")
    email = serializers.CharField(source = "user.email")
    rol = serializers.CharField(source = "user.rol")

    class Meta: 
        model = Patient 
        fields = ["id", "first_name", "last_name", "email", "rut", "telefono", "rol"]

        read_only_fields = ["id", "rut", "rol"]

    def update(self, instance, validated_data):

        user_data = validated_data.pop("user", {})

        for key, value in user_data.items():
            setattr(instance.user, key, value,)

        instance.user.save()

        for key, value in validated_data.items():
            setattr(instance, key, value)

        instance.save()

        return instance