from rest_framework import serializers
from .models import Order
from products.models import Product

class ProductInlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price", "image"]

class OrderSerializer(serializers.ModelSerializer):
    items = ProductInlineSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = "__all__"
