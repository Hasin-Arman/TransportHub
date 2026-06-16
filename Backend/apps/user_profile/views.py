from django.shortcuts import render
from rest_framework.views import APIView, status
from rest_framework.response import Response
from .models import UserProfile
from .serializers import UserProfileSerializer

# Create your views here.
class UserProfileView(APIView):
    def post(self, request):
        data = request.data
        serializer = UserProfileSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User profile created successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)