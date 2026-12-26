from django.urls import path

from .views import (
    ProductListView,
    ProductDetailView,
    OrderListCreateView,
    OrderDeleteView,
)

urlpatterns = [
    path("products/", ProductListView.as_view(), name="product-list"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product-detail"),

    path("orders/", OrderListCreateView.as_view(), name="order-list-create"),
    path("orders/<int:pk>/", OrderDeleteView.as_view(), name="order-delete"),
]
