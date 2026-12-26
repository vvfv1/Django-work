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


@admin.register(Order)
class OrderAdmin(ExportMixin, SimpleHistoryAdmin):
    resource_class = OrderResource
    list_display = ("id", "product", "owner", "quantity")
    list_filter = ("owner",)