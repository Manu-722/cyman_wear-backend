from django.shortcuts import render
from rest_framework import generics
from .models import Review
from .serializers import ReviewSerializer

# Create your views here.
class ReviewCreateView(generics.CreateAPIView):
    serializer_class = ReviewSerializer

class ReviewListView(generics.ListAPIView):
    queryset = Review.objects.filter(approved=True)
    serializer_class = ReviewSerializer

class ProductReviewView(generics.ListAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        product_id = self.kwargs["product_id"]
        return Review.objects.filter(product_id=product_id, approved=True)
