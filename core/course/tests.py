from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import Course

# Create your tests here.
User = get_user_model()

class LessonTestCases(APITestCase):
    
    def setUp(self):
        # create admin user
        self.admin = User.objects.create_superuser(
            email="admin@gmail.com", firstname="Admin", lastname="User", password="adminpassword")
        
        # create normal user
        self.user = User.objects.create_user(
            email="user@gmail.com", firstname="Normal", lastname="user", password="userpassword")
        
        # create a user thats an instructor
        self.instructor = User.objects.create_user(
        email="instructor@gmail.com",
        firstname="Teach",
        lastname="User",
        password="testpassword",
        role="INSTRUCTOR"
        )
        
        # create a course
        self.course = Course.objects.create(
            title = "title", description = "a description", price = 10, category="category", instructor=self.instructor
        )
        
        self.list_url = reverse("course-list")
        self.detail_url = reverse("course-detail", args=[self.course.id])
        
        
    def test_admin_can_create_course(self):
        data ={
        "title": "title", 
        "description": "a description", 
        "price": 10, 
        "category": "category"
        }
        self.client.force_authenticate(user=self.admin)
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
    def test_an_instructor_can_create_course(self):
        data ={
        "title": "title", 
        "description": "a description", 
        "price": 10, 
        "category": "category"
        }
        self.client.force_authenticate(user=self.instructor)
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
    def test_instructor_can_list_courses(self):
        self.client.force_authenticate(user=self.instructor)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_a_normal_user_cannot_create_course(self):
        data ={
        "title": "title", 
        "description": "a description", 
        "price": 10, 
        "category": "category"
        }
        self.client.force_authenticate(user=self.user)
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
    def test_unauthenticated_can_list_courses(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_unauthenticated_can_retrieve_courses(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_an_instructor_can_delete_course(self):
        self.client.force_authenticate(user=self.instructor)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)