from django.urls import path 
from .views import RegisterRRHHView

urlpatterns = [
    path("register/", RegisterRRHHView.as_view(), name = "register")
]