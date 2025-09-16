from lesson.models import Lesson
from rest_framework import serializers
from course.models import Course

class LessonSerializer(serializers.ModelSerializer):
    course = serializers.StringRelatedField(read_only=True)
    course_id = serializers.IntegerField()
    owner = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Lesson
        fields = '__all__'
        
    def get_owner(self, obj):
        return obj.owner.email
        
    def create(self, validated_data):
        request = self.context.get('request')
        course_id = validated_data.pop('course_id')
        try:
            course = Course.objects.get(id=course_id)
        except Course.DoesNotExist:
            raise serializers.ValidationError ("Course does not exist")
        validated_data['course'] = course
        validated_data['owner'] = request.user
        
        return super().create(validated_data)
        