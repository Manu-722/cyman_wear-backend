from django.urls import path
from .views import ReviewCreateView, ReviewListView, ProductReviewView

urlpatterns = [
    path("", ReviewListView.as_view(), name="review-list"),
    path("create/", ReviewCreateView.as_view(), name="review-create"),
    path("product/<int:product_id>/", ProductReviewView.as_view(), name="product-reviews"),
]
