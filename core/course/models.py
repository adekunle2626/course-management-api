from django.db import models
from user.models import User

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=3, null=True, blank=True)
    category = models.CharField(max_length=60)
    instructor = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now=True)
    students = models.ManyToManyField(User, related_name='enrolled')
    
    def __str__(self):
        return self.title
    