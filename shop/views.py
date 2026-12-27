from rest_framework import generics, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser

from .models import Product, Order
from .serializers import (
    ProductSerializer,
    ProductCreateSerializer,
    OrderSerializer,
)

from .filters import ProductFilter

class ProductPagination(PageNumberPagination):
    page_size = 10


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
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
        product = self.get_object()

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
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializer
    permission_classes = [IsAdminUser]


class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(
            owner=self.request.user
        ).select_related("product").order_by("id")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class OrderDeleteView(generics.DestroyAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(owner=self.request.user)
