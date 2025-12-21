from rest_framework import status
import random
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import TypingText, TypingResult, User
from .serializers import UserSerializer, TypingTextSerializer, TypingResultSerializer
from django.contrib.auth import authenticate

# Signup View
@api_view(['POST'])
def signup(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Login View
@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user:
        serializer = UserSerializer(user)
        return Response({
            "message": "Login successful",
            "user": serializer.data
        }, status=status.HTTP_200_OK)

    return Response(
        {"detail": "Invalid username or password"},
        status=status.HTTP_400_BAD_REQUEST
    )

# Logout View
@api_view(['POST'])
def logout(request):
    if hasattr(request.user, 'auth_token'):
        request.user.auth_token.delete()

    return Response({"message": "Logged out successfully"}, status=status.HTTP_200_OK)

# Typing Test View
@api_view(["GET"])
def get_typing_text(request):
    difficulty = request.GET.get("difficulty", "easy")
    texts = TypingText.objects.filter(difficulty=difficulty)

    if not texts.exists():
        return Response({"error": "No texts found"}, status=404)

    text = random.choice(texts)
    serializer = TypingTextSerializer(text)
    return Response(serializer.data)

# Typing Result Save View
@api_view(["POST"])
def save_typing_result(request):
    username = request.data.get("username")
    wpm = request.data.get("wpm")
    accuracy = request.data.get("accuracy")
    duration = request.data.get("duration")
    difficulty = request.data.get("difficulty")

    if not username:
        return Response({"error": "Username is required"}, status=400)

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    result = TypingResult.objects.create(
        user=user,
        wpm=wpm,
        accuracy=accuracy,
        duration=duration,
        difficulty=difficulty
    )

    serializer = TypingResultSerializer(result)
    return Response(serializer.data, status=201)

# Typing Result View
@api_view(["GET"])
def get_user_typing_results(request):
    username = request.GET.get("username")

    if not username:
        return Response({"error": "Username is required"}, status=400)

    results = TypingResult.objects.filter(user__username=username).order_by("-created_at")
    serializer = TypingResultSerializer(results, many=True)
    return Response(serializer.data)

# Delete History View
@api_view(['DELETE'])
def clear_typing_history(request):
    username = request.data.get("username")
    if not username:
        return Response({"error": "Username required"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    TypingResult.objects.filter(user=user).delete()
    return Response({"message": "Typing history cleared."}, status=status.HTTP_200_OK)
