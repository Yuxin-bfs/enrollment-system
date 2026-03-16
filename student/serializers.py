from rest_framework import serializers
from .models import Student, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Student
        fields = '__all__'


class EnrollmentSerializer(serializers.ModelSerializer):
    # Shows full student and event details in the response
    student_detail = StudentSerializer(source='student', read_only=True)
    event_name     = serializers.CharField(source='event.event_name', read_only=True)

    class Meta:
        model  = Enrollment
        fields = '__all__'