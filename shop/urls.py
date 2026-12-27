"""Маршруты API приложения интернет-магазина."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    OrderDeleteView,
    OrderListCreateView,
    ProductCreateView,
    ProductViewSet,
    ProductsByCategoryView,
    ProductsByPriceView,
)



router = DefaultRouter()
router.register("products", ProductViewSet, basename="product")

urlpatterns = [
    path(
        "products/by-price/",
        ProductsByPriceView.as_view(),
        name="products-by-price",
    ),
    path("", include(router.urls)),
    path("orders/", OrderListCreateView.as_view(), name="order-list-create"),
    path("orders/<int:pk>/", OrderDeleteView.as_view(), name="order-delete"),
    path(
        "manage/products/",
        ProductCreateView.as_view(),
        name="manage-products-create",
    ),
    path(
        "categories/<int:category_id>/products/",
        ProductsByCategoryView.as_view(),
        name="products-by-category",
    ),
]
