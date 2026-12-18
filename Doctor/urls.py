from django.urls import path
from rest_framework_simplejwt.views import TokenBlacklistView
from .views import RegisterDoctorView, ProfileDoctorView, LoginDoctorView,  ListDoctorView, UpdateDoctorView, SearchDoctorView, DelateDoctorView, SearchFieldDoctorView

urlpatterns = [
    path("register/", RegisterDoctorView.as_view(), name = "register"),
    path("profile/", ProfileDoctorView.as_view(), name = "profile"),
    path("login/",LoginDoctorView.as_view(), name = "login" ),
    path("logout/", TokenBlacklistView.as_view(), name = "logout"),
    path("list/", ListDoctorView.as_view(), name = "list"),
    path("update/<int:pk>/", UpdateDoctorView.as_view(), name = "update"), 
    path("search/<int:pk>/", SearchDoctorView.as_view(), name = "search-id"),
    path("search/", SearchFieldDoctorView.as_view(), name = "search-fields"), 
    path("delete/<int:pk>/", DelateDoctorView.as_view(), name = "delete")
]