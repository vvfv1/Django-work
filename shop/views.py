"""Представления API для товаров и заказов интернет-магазина."""

from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, viewsets
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from .filters import ProductFilter
from .models import Order, Product
from .serializers import (
    OrderSerializer,
    ProductCreateSerializer,
    ProductSerializer,
)


class ProductPagination(PageNumberPagination):
    """Настраивает постраничный вывод каталога товаров."""

    page_size = 10


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """Предоставляет публичный просмотр и фильтрацию товаров."""

    queryset = Product.objects.select_related("category").order_by(
        "name", "id"
    )
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    pagination_class = ProductPagination
    filterset_class = ProductFilter
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ["name"]

    @action(detail=False, methods=["get"])
    def wireless(self, request):
        """Возвращает список беспроводных товаров."""
        products = self.get_queryset().filter(wireless=True)
        page = self.paginate_queryset(products)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(
        detail=True,
        methods=["post"],
        url_path="create-orders",
        permission_classes=[IsAuthenticated],
    )
    def create_orders(self, request, pk=None):
        """Создаёт заказ выбранного товара для текущего пользователя."""
        product = get_object_or_404(
            self.filter_queryset(self.get_queryset()),
            pk=pk,
        )
        self.check_object_permissions(request, product)

        serializer = OrderSerializer(
            data={
                "product": product.id,
                "quantity": request.data.get("quantity"),
            },
            context={"request": request},
        )

        serializer.is_valid(raise_exception=True)
        serializer.save(owner=request.user)

        return Response(serializer.data, status=201)


class ProductCreateView(generics.CreateAPIView):
    """Позволяет администратору добавлять товары."""

    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializer
    permission_classes = [IsAdminUser]

class ProductsByCategoryView(generics.ListAPIView):
    """Возвращает товары выбранной категории."""

    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    pagination_class = ProductPagination

    def get_queryset(self):
        """Фильтрует товары по идентификатору категории из URL."""
        category_id = self.kwargs["category_id"]

        return (
            Product.objects.filter(category_id=category_id)
            .select_related("category")
            .order_by("name", "id")
        )


class ProductsByPriceView(generics.ListAPIView):
    """Возвращает товары с фильтрацией по минимальной цене."""

    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    pagination_class = ProductPagination

    def get_queryset(self):
        """Фильтрует товары по минимальной цене из параметров запроса."""
        products = Product.objects.select_related("category")

        min_price = self.request.query_params.get("min_price")

        if min_price is not None:
            products = products.filter(price__gte=min_price)

        return products.order_by("name", "id")


class OrderListCreateView(generics.ListCreateAPIView):
    """Позволяет пользователю просматривать и создавать свои заказы."""

    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Возвращает заказы только текущего пользователя."""
        return (
            Order.objects.filter(owner=self.request.user)
            .select_related("product")
            .order_by("id")
        )

    def perform_create(self, serializer):
        """Назначает текущего пользователя владельцем заказа."""
        serializer.save(owner=self.request.user)


class OrderDeleteView(generics.DestroyAPIView):
    """Позволяет пользователю удалять только собственные заказы."""

    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Возвращает только заказы текущего пользователя."""
        return Order.objects.filter(owner=self.request.user)
