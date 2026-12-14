from rest_framework.generics import CreateAPIView, RetrieveAPIView
from rest_framework_simplejwt.views import TokenObtainPairView 
from rest_framework.permissions import IsAuthenticated
from .serializers import RegisterRRHHSerializer
from .models import RRHH

class RegisterRRHHView(CreateAPIView):
    queryset = RRHH.objects.all()
    serializer_class =  RegisterRRHHSerializer