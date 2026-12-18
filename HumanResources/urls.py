from django.urls import path 
from .views import RegisterRRHHView, LoginRRHHView

urlpatterns = [
    path("register/", RegisterRRHHView.as_view(), name = "register"),
    path("login/", LoginRRHHView.as_view(), name = "login")
]