from rest_framework import permissions
from rest_framework.permissions import BasePermission


class UserStatusPermissions(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.status == 'pro':
            return True
        elif request.user.status == 'simple' and obj.movie_status == 'simple':
            return True
        return False


class CreatePermissions(BasePermission):
    def has_permission(self, request, view):
        if request.user.status == 'pro':
            return True
        else:
            return False