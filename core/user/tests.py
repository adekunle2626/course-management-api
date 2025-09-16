from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model


User = get_user_model()

class UserTests(APITestCase):

    def setUp(self):
        # Create an admin user
        self.admin = User.objects.create_superuser(
            email="admin@mail.com", firstname="Admin", lastname="User",
            password="adminpassword"
        )
        # Create a normal user
        self.user = User.objects.create_user(
            email="user@mail.com", firstname="John", lastname="Doe",
            password="userpassword"
        )

        self.register_url = reverse("register")  # name in urls.py for RegisterView
        self.user_list_url = reverse("user-list")  # from router
        self.login_url = reverse("login")
        self.user_detail_url = reverse("user-detail", args=[self.user.id])

    
    def test_user_cannot_retrieve_other_user(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.user_detail_url, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        other_url = reverse("user-detail", args=[self.admin.id])
        response = self.client.get(other_url, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_admin_can_retrieve_any_user(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.get(self.user_detail_url, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["email"], "user@mail.com")
        
    def test_admin_can_delete_any_user(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.delete(self.user_detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
    def test_any_body_can_register(self):
        data = {
            "email": "example@gmail.com",
            "firstname": "firstname",
            "lastname": "lastname",
            "password": "pas123"
        }
        response = self.client.post(self.register_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
    def test_unauthenticated_user_cannot_list_other_users(self):
        response = self.client.get(self.user_list_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        