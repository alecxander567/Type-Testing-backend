from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import UserSerializer
from django.contrib.auth import authenticate

# Signup
@api_view(['POST'])
def signup(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Login
@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if user:
        return Response({"message": "Login successful"}, status=status.HTTP_200_OK)
    return Response({"detail": "Invalid username or password"}, status=status.HTTP_400_BAD_REQUEST)

# Logout
@api_view(['POST'])
def logout(request):
    if hasattr(request.user, 'auth_token'):
        request.user.auth_token.delete()

    return Response({"message": "Logged out successfully"}, status=status.HTTP_200_OK)