from rest_framework import serializers
from .models import User, TypingText, TypingResult

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'profile_image', 'bio']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User.objects.create_user(
            username=validated_data['username'],
            password=password
        )

        user.profile_image = validated_data.get('profile_image', None)
        user.bio = validated_data.get('bio', '')
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        if password:
            instance.set_password(password)

        instance.profile_image = validated_data.get('profile_image', instance.profile_image)
        instance.bio = validated_data.get('bio', instance.bio)

        instance.save()
        return instance

class TypingTextSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypingText
        fields = "__all__"

class TypingResultSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = TypingResult
        fields = ['id', 'username', 'wpm', 'accuracy', 'duration', 'difficulty', 'created_at', 'user']

class UserProfileStatsSerializer(serializers.Serializer):
    username = serializers.CharField()
    best_wpm = serializers.IntegerField()
    best_accuracy = serializers.FloatField()
    preferred_difficulty = serializers.CharField()


