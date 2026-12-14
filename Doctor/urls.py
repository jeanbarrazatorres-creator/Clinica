from django.urls import path 
from .views import RegisterDoctorView, ProfileDoctorView, LoginDoctorView

urlpatterns = [
    path("register/", RegisterDoctorView.as_view(), name = "register"),
    path("profile/", ProfileDoctorView.as_view(), name = "profile"),
    path("login/",LoginDoctorView.as_view(), name = "login" )
]