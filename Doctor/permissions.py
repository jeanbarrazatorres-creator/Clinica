from rest_framework.permissions import BasePermission

class rrhh_and_doctor(BasePermission):

    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):

        if request.user.rol == "rrhh":
            return True 
        return obj.user == request.user 

class IsRRHH(BasePermission):

    def has_permission(self, request, view):
        return (request.user.is_authenticated and request.user.rol == "rrhh")
