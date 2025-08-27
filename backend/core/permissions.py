from rest_framework.permissions import BasePermission, SAFE_METHODS
def user_in_group(user, group_name):
    return user.is_authenticated and (user.is_superuser or user.groups.filter(name=group_name).exists())
class IsSales(BasePermission):
    def has_permission(self, request, view):
        return user_in_group(request.user, "sales")
class IsWarehouse(BasePermission):
    def has_permission(self, request, view):
        return user_in_group(request.user, "warehouse")
class IsProduction(BasePermission):
    def has_permission(self, request, view):
        return user_in_group(request.user, "production")
class ReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS
