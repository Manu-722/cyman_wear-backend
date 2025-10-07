from django.db import models
from products.models import Product

# Create your models here.
class UserProfile(models.Model):
    firebase_uid = models.CharField(max_length=100, unique=True)
    email = models.EmailField()
    name = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    wishlist = models.ManyToManyField(Product, blank=True)

    def __str__(self):
        return self.email
