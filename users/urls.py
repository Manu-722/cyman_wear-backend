from django.urls import path
from .views import UserProfileCreateView, UserProfileDetailView

urlpatterns = [
    path("create/", UserProfileCreateView.as_view(), name="user-create"),
    path("<str:firebase_uid>/", UserProfileDetailView.as_view(), name="user-detail"),
]
