from django.contrib import admin
from .models import Lesson

# Register your models here.
@admin.register(Lesson)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id','course', 'title']
