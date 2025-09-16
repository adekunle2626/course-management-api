from course.models import Course
from rest_framework import serializers

class CourseSerializer(serializers.ModelSerializer):
    instructor = serializers.StringRelatedField(read_only=True)
    students = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Course
        fields = '__all__'
        
    def get_students(self, obj):
        return f"{obj.students.count()} students enrolled in this course."
    
    def create(self, validated_data):
        request = self.context.get('request')
        validated_data['instructor'] = request.user
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        request = self.context.get('request')
        instance.instructor = request.user     # OR validated_data['instructor'] = request.user
        return super().update(instance, validated_data)