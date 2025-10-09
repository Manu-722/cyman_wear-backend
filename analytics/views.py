from django.shortcuts import render
from rest_framework import generics
from .models import ProductView, ClickEvent, Conversion
from .serializers import ProductViewSerializer, ClickEventSerializer, ConversionSerializer


# Create your views here.
class ProductViewCreate(generics.CreateAPIView):
    serializer_class = ProductViewSerializer

class ClickEventCreate(generics.CreateAPIView):
    serializer_class = ClickEventSerializer

class ConversionCreate(generics.CreateAPIView):
    serializer_class = ConversionSerializer

class ProductViewList(generics.ListAPIView):
    queryset = ProductView.objects.all()
    serializer_class = ProductViewSerializer
