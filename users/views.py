from django.shortcuts import render
from rest_framework import generics
from .models import UserProfile
from .serializers import UserProfileSerializer


# Create your views here.
class UserProfileCreateView(generics.CreateAPIView):
    serializer_class = UserProfileSerializer

class UserProfileDetailView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    lookup_field = "firebase_uid"
