from .serializers import UserSerializer, LogInSerializer
from user.models import User
from rest_framework import viewsets, generics,status
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from .permissions import IsSelfOrAdmin
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.core.exceptions import PermissionDenied

class UserView(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    # queryset = User.objects.all()
    
    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            raise PermissionDenied("You are not a logged in user")
        if user.is_staff:
            return User.objects.all()
        return User.objects.filter(id=user.id)
    
    def create(self, request):
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
    
    def get_permissions(self):    
        if self.action =='list':
            return [IsAdminUser()]       
        elif self.action in ['retrieve', 'update', 'partial-update']:
            return [IsSelfOrAdmin()]    
        elif self.action == 'destroy':
            return [IsAdminUser()]       
        return super().get_permissions()
    

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        refresh = RefreshToken.for_user(user)
        data = serializer.data
        data['refresh'] = str(refresh)
        data['access'] = str(refresh.access_token)
        return Response(data, status=status.HTTP_201_CREATED)
    
    
        
        
class LoginView(generics.CreateAPIView):
    serializer_class = LogInSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data, status=status.HTTP_201_CREATED)