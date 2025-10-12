from django.contrib import admin
from .models import Product

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "price", "stock", "featured", "created_at")
    list_filter = ("category", "featured", "brand")
    search_fields = ("name", "brand", "description")
