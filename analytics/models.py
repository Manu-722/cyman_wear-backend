from django.db import models
from products.models import Product
from users.models import UserProfile

# Create your models here.
class ProductView(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

class ClickEvent(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.SET_NULL, null=True, blank=True)
    location = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

class Conversion(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.SET_NULL, null=True, blank=True)
    order_id = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)
