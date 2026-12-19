from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView
from rest_framework_simplejwt.views import TokenObtainPairView 
from rest_framework.filters import SearchFilter
from rest_framework.permissions import AllowAny
from .serializers import RegisterRRHHSerializer, LoginRRHHSerializer, ProfileRRHHSerializer, UserSerializer
from Doctor.permissions import IsRRHH
from .models import RRHH
from User.models import User 

class RegisterRRHHView(CreateAPIView):

    queryset = RRHH.objects.all()
    serializer_class =  RegisterRRHHSerializer
    permission_classes = [AllowAny]

class LoginRRHHView(TokenObtainPairView):

    serializer_class = LoginRRHHSerializer
    permission_classes = [AllowAny]

class ProfileRRHHView(RetrieveAPIView):

    queryset = RRHH.objects.all()
    serializer_class = ProfileRRHHSerializer
    permission_classes = [IsRRHH]

    def get_object(self):
        return RRHH.objects.get(user = self.request.user)

class ListRRHHView(ListAPIView):

    queryset = RRHH.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsRRHH]

class UpdateRRHHView(UpdateAPIView):

    queryset = RRHH.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsRRHH]

class SearchRRHHView(RetrieveAPIView): 

    queryset = RRHH.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsRRHH]

class SearchRRHHForFieldsView(ListAPIView):

    queryset = RRHH.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsRRHH]

    filter_backends = [SearchFilter]

    search_fields = ["user__first_name", "user__last_name"]

class DeleteRRHHView(DestroyAPIView):

    queryset = User.objects.all()
    permission_classes = [IsRRHH]