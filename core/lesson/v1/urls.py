from rest_framework.routers import DefaultRouter
from .views import LessonView
from django.urls import path, include

router = DefaultRouter()
router.register('lesson', LessonView, basename='lesson'),

urlpatterns = [
    path('', include(router.urls)),
]