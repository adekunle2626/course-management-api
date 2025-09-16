from .serializers import CourseSerializer
from lesson.v1.serializers import LessonSerializer
from course.models import Course
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .permissions import IsInstructor, IsEnrolled
from rest_framework.permissions import IsAuthenticated, AllowAny
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework.views import status

class CourseView(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    
    @swagger_auto_schema(
        method='post', responses={200: openapi.Response('successfully enrolled')}
    )
    @action(detail=True, methods=["post"])
    def enroll(self, request, pk=None):
        course = self.get_object()
        course.students.add(request.user)
        return Response({"status": "enrolled"}, status=status.HTTP_200_OK)
    
    
    @swagger_auto_schema(
        method='get', responses={200: CourseSerializer(many=True)}
    )
    @action(detail=False, methods=['get'], permission_classes=[IsEnrolled])
    def course_enrolled(self,request):
        user = self.request.user
        
        if user.is_staff:
            courses = Course.objects.all()
        elif user.role == "INSTRUCTOR":
            return Course.objects.filter(instructor=user)
        elif user.role =="STUDENT":
            courses = Course.objects.filter(students=user)
        else:
            return Response(
            {"detail": "You do not have permission."},
            status=status.HTTP_403_FORBIDDEN
        )
        serializer = self.get_serializer(courses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(
        method="get",
        responses={200: LessonSerializer(many=True)}
    )
    @action(detail=True, methods=["get"], permission_classes=[IsEnrolled])
    def lessons(self, request, pk=None):
        course = self.get_object()
        user = self.request.user
        
        if user.is_staff or user.role == "INSTRUCTOR":
            lessons = course.lessons.all()   # course.lessons.all()... the "lessons" meaning the related name in the Lesson model
        elif course.students.filter(id=user.id).exists():
            lessons = course.lessons.all()   
        else:
            return Response(
            {"detail": "You are not enrolled in this course."},
            status=status.HTTP_403_FORBIDDEN
        )
        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [AllowAny()]
        elif self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsInstructor()]
        return [IsAuthenticated()]