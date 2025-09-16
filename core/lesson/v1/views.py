from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import LessonSerializer
from lesson.models import Lesson
from .permissions import IsInstructorOrEnrolledOrStaff


class LessonView(viewsets.ModelViewSet):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()
    
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Lesson.objects.all()
        if user.is_authenticated and user.role == "INSTRUCTOR":
            return Lesson.objects.filter(course__instructor=user)
        return Lesson.objects.filter(course__students=user)

    
    def get_permissions(self):
        if self.action in ["list", "retrieve", "create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsInstructorOrEnrolledOrStaff()]
        return super().get_permissions()

    

       
        
        

    