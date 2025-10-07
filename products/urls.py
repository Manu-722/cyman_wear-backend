
from django.urls import path
from .views import ProductListView, ProductDetailView, FeaturedProductView

urlpatterns = [
    path("", ProductListView.as_view(), name="product-list"),
    path("<int:id>/", ProductDetailView.as_view(), name="product-detail"),
    path("featured/", FeaturedProductView.as_view(), name="featured-products"),
]