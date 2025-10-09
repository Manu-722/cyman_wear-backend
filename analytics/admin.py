from django.contrib import admin
from .models import ProductView, ClickEvent, Conversion

# Register your models here.
admin.site.register(ProductView)
admin.site.register(ClickEvent)
admin.site.register(Conversion)
