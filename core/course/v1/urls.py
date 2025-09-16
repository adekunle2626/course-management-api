from rest_framework.routers import DefaultRouter
from .views import CourseView
from django.urls import path, include

router = DefaultRouter()
router.register('course', CourseView, basename='course')

urlpatterns = [
    path('', include(router.urls)),
]