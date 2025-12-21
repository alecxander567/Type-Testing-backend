from rest_framework import serializers
from .models import User, TypingText, TypingResult

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user

class TypingTextSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypingText
        fields = "__all__"

class TypingResultSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = TypingResult
        fields = ['id', 'username', 'wpm', 'accuracy', 'duration', 'difficulty', 'created_at', 'user']


