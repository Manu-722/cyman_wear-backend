from django.db import models
from products.models import Product
from users.models import UserProfile

# Create your models here.
class Order(models.Model):
    PAYMENT_METHODS = [
        ("Stripe", "Stripe"),
        ("MPesa", "M-Pesa"),
    ]
    ORDER_STATUS = [
        ("Pending", "Pending"),
        ("Shipped", "Shipped"),
        ("Delivered", "Delivered"),
    ]

    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    items = models.ManyToManyField(Product)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment_status = models.BooleanField(default=False)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_METHODS)
    order_status = models.CharField(max_length=10, choices=ORDER_STATUS, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.email}"
