from django.urls import path 
from .views import RegisterRRHHView, LoginRRHHView, ProfileRRHHView, UpdateAPIView, ListRRHHView, SearchRRHHForFieldsView, SearchRRHHView, DeleteRRHHView

urlpatterns = [
    path("register/", RegisterRRHHView.as_view(), name = "register"),
    path("login/", LoginRRHHView.as_view(), name = "login"), 
    path("profile/", ProfileRRHHView.as_view(), name = "profile"), 
    path("list/", ListRRHHView.as_view(), name = "list"),
    path("update/<int:pk>/", UpdateAPIView.as_view(), name = "update"),
    path("search/<int:pk>/", SearchRRHHView.as_view(), name = "search"), 
    path("search/", SearchRRHHView.as_view(), name = "search-fields"),
    path("delete/<int:pk>/", DeleteRRHHView.as_view(), name = "delete")
]