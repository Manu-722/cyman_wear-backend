from rest_framework import serializers
from .models import ProductView, ClickEvent, Conversion

class ProductViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductView
        fields = "__all__"

class ClickEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClickEvent
        fields = "__all__"

class ConversionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conversion
        fields = "__all__"
