from django.shortcuts import render
from rest_framework import generics
from .models import Notification
from .serializers import NotificationSerializer

# Create your views here.
class NotificationCreateView(generics.CreateAPIView):
    serializer_class = NotificationSerializer

class NotificationListView(generics.ListAPIView):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer

class UserNotificationView(generics.ListAPIView):
    serializer_class = NotificationSerializer

    def get_queryset(self):
        user_id = self.kwargs["user_id"]
        return Notification.objects.filter(user_id=user_id)
