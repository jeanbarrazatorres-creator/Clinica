from rest_framework.generics import CreateAPIView, RetrieveAPIView
from rest_framework_simplejwt.views import TokenObtainPairView 
from rest_framework.permissions import IsAuthenticated
from .serializers import RegisterDoctorSerializer, ProfileDoctorSerializer, LoginDoctorSerializer
from .models import Doctor 

class RegisterDoctorView(CreateAPIView):
    queryset = Doctor.objects.all()
    serializer_class =  RegisterDoctorSerializer

class ProfileDoctorView(RetrieveAPIView):
    queryset = Doctor.objects.all()
    serializer_class = ProfileDoctorSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return Doctor.objects.get(user = self.request.user)

class LoginDoctorView(TokenObtainPairView):
    serializer_class = LoginDoctorSerializer

