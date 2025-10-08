from django.urls import path
from .views import NotificationCreateView, NotificationListView, UserNotificationView

urlpatterns = [
    path("", NotificationListView.as_view(), name="notification-list"),
    path("create/", NotificationCreateView.as_view(), name="notification-create"),
    path("user/<int:user_id>/", UserNotificationView.as_view(), name="user-notifications"),
]
