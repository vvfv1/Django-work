"""Маршруты API приложения интернет-магазина."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    OrderDeleteView,
    OrderListCreateView,
    ProductCreateView,
    ProductViewSet,
)


router = DefaultRouter()
router.register("products", ProductViewSet, basename="product")

urlpatterns = [
    path("", include(router.urls)),
    path("orders/", OrderListCreateView.as_view(), name="order-list-create"),
    path("orders/<int:pk>/", OrderDeleteView.as_view(), name="order-delete"),
    path(
        "manage/products/",
        ProductCreateView.as_view(),
        name="manage-products-create",
    ),
]
