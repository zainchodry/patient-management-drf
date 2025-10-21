from rest_framework import permissions





class IsOwnerOrDoctor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role in ['doctor', 'admin']:
            return True
        return obj.user == user
