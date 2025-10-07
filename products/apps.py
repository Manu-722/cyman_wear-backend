from django.apps import AppConfig
from django.contrib import admin
from .models import Product


class ProductsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'products'
admin.site.register(Product)
