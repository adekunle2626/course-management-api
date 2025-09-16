from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import UserView, RegisterView, LoginView

router = DefaultRouter()
router.register('user', UserView, basename='user')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login')
]