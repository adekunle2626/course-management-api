from rest_framework import permissions

class IsInstructorOrEnrolledOrStaff(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated
        return request.user.is_authenticated and (request.user.is_staff or request.user.role == "INSTRUCTOR")
        
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return obj.course.students.filter(id=request.user.id).exists()
        return request.user == obj.owner or request.user.is_staff