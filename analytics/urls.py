from django.urls import path
from .views import (
    ProductViewCreate, ClickEventCreate, ConversionCreate, ProductViewList
)

urlpatterns = [
    path("views/", ProductViewList.as_view(), name="view-list"),
    path("views/create/", ProductViewCreate.as_view(), name="view-create"),
    path("clicks/create/", ClickEventCreate.as_view(), name="click-create"),
    path("conversions/create/", ConversionCreate.as_view(), name="conversion-create"),
]
