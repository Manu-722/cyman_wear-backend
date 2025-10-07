from rest_framework import serializers
from .models import UserProfile
from products.models import Product

class ProductInlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price", "image"]

class UserProfileSerializer(serializers.ModelSerializer):
    wishlist = ProductInlineSerializer(many=True, read_only=True)

    class Meta:
        model = UserProfile
        fields = "__all__"
