from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from import_export.admin import ExportMixin
from .resources import ProductResource, OrderResource

from .models import Category, Product, Order


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(ExportMixin, SimpleHistoryAdmin):
    resource_class = ProductResource
    list_display = (
        "id",
        "name",
        "category",
        "price",
        "max_per_order",
        "wireless",
        "in_stock",
    )
    list_filter = ("category", "wireless", "in_stock")
    search_fields = ("name",)

    def get_export_queryset(self, request):
        return Product.objects.select_related("category").order_by("id")


@admin.register(Order)
class OrderAdmin(ExportMixin, SimpleHistoryAdmin):
    resource_class = OrderResource
    list_display = ("id", "product", "owner", "quantity")
    list_filter = ("owner",)

    def get_export_queryset(self, request):
        return Order.objects.select_related(
            "product", "owner"
        ).order_by("id")