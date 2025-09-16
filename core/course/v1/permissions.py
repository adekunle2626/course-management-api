from rest_framework import permissions

class IsInstructor(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        else:
            return (request.user.is_authenticated and request.user.role == 'INSTRUCTOR') or request.user.is_staff
        
    def has_object_permission(self, request, view, obj):
        return request.user == obj.instructor
    
class IsEnrolled(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.is_authenticated and (
                obj.students.filter(id=request.user.id).exists()
                or obj.instructor == request.user
                or obj.user.is_staff
            )