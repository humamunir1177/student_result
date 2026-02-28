from rest_framework import serializers
from .models import Result, User

class ResultSerializer(serializers.ModelSerializer):
    grade = serializers.ReadOnlyField()  

    class Meta:
        model = Result
        fields = ['id', 'student', 'subject', 'marks', 'grade']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'role']