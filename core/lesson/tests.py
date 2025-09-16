from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import Lesson
from course.models import Course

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
        self.course.students.add(self.user)
        
        # create lesson
        self.lesson = Lesson.objects.create(
            course = self.course,
            owner = self.instructor,
            title = "a Tiele",
            text = "A text field",
            url = "url.com"
        )
        
        self.list_url = reverse('lesson-list')
        self.detail_url = reverse('lesson-detail', args=[self.lesson.id])
        
        
    def test_admin_user_can_create_lesson(self):
        data = {
            "course_id": self.course.id,
            "title": "a Tiele",
            "text": "A text field",
            "url": "https://url.com"
            }
        self.client.force_authenticate(user=self.admin)
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
    def test_admin_user_can_list_lessons(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_Instructors_can_create_lessons(self):
        data = {
            "course_id": self.course.id,
            "title": "a Tiele",
            "text": "A text field",
            "url": "https://url.com"
            }
        self.client.force_authenticate(user=self.instructor)
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
    def test_normal_user_cannot_create_lessons(self):
        data = {
            "course_id": self.course.id,
            "title": "a Tiele",
            "text": "A text field",
            "url": "https://url.com"
            }
        self.client.force_authenticate(user=self.user)
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)