from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView
from rest_framework_simplejwt.views import TokenObtainPairView 
from rest_framework.permissions import AllowAny
from .serializers import RegisterDoctorSerializer, ProfileDoctorSerializer, LoginDoctorSerializer, UserSerializer
from .models import Doctor 
from User.models import User 
from .permissions import IsRRHH , rrhh_and_doctor

class RegisterDoctorView(CreateAPIView):

    queryset = Doctor.objects.all()
    serializer_class =  RegisterDoctorSerializer
    permission_classes = [IsRRHH]

class ProfileDoctorView(RetrieveAPIView):

    queryset = Doctor.objects.all()
    serializer_class = ProfileDoctorSerializer
    permission_classes = [rrhh_and_doctor]

    def get_object(self):
        return Doctor.objects.get(user = self.request.user)

class LoginDoctorView(TokenObtainPairView):
    serializer_class = LoginDoctorSerializer
    permission_classes = [AllowAny]

class ListDoctorView(ListAPIView):

    queryset= Doctor.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsRRHH]

class UpdateDoctorView(UpdateAPIView):

    queryset = Doctor.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsRRHH]

class SearchDoctorView(RetrieveAPIView):

    queryset = Doctor.objects.all()
    permission_classes = UserSerializer
    parser_classes = [IsRRHH]

class DelateDoctorView(DestroyAPIView):
    queryset = User.objects.all()
    permission_classes = [IsRRHH]


