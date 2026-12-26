from rest_framework import generics
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer

from .filters import ProductFilter

class ProductPagination(PageNumberPagination):
    page_size = 10


class ProductListView(generics.ListAPIView):
    queryset = Product.objects.select_related("category").order_by(
        "name", "id"
    )
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    pagination_class = ProductPagination
    filterset_class = ProductFilter
    filter_backends = [ DjangoFilterBackend, SearchFilter ]
    search_fields = ["name"]


class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]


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
