from rest_framework import permissions




class IsPatientOrDoctor(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role == 'admin':
            return True
        if user.role == 'patient':
            return obj.patient.user == user
        if user.role == 'doctor':
            return obj.doctor.user == user
        return False
