"""Настройки административной панели интернет-магазина."""

from django.contrib import admin
from import_export.admin import ExportMixin
from simple_history.admin import SimpleHistoryAdmin

from .models import Category, Order, Product
from .resources import OrderResource, ProductResource


class ProductInline(admin.TabularInline):
    """Отображает товары внутри страницы категории."""

    model = Product
    extra = 0
    fields = (
        "name",
        "max_per_order",
        "price",
        "wireless",
        "in_stock",
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Настройки отображения категорий в админке."""

    list_display = ("id", "name")
    search_fields = ("name",)
    inlines = [ProductInline]


@admin.register(Product)
class ProductAdmin(ExportMixin, SimpleHistoryAdmin):
    """Настройки товаров, истории изменений и экспорта."""

    resource_class = ProductResource

    list_display = (
        "id",
        "name",
        "category",
        "price",
        "max_per_order",
        "wireless",
        "in_stock",
        "max_order_cost",
    )

    list_filter = ("category", "wireless", "in_stock")
    search_fields = ("name",)

    fieldsets = (
        ("Основная информация", {
            "fields": ("name", "category"),
        }),
        ("Условия заказа и цена", {
            "fields": ("price", "max_per_order"),
        }),
        ("Характеристики и наличие", {
            "fields": ("wireless", "in_stock"),
        }),
    )

    @admin.display(description="Стоимость заказа по лимиту")
    def max_order_cost(self, obj):
        """Вычисляет максимальную стоимость заказа товара."""
        return obj.price * obj.max_per_order

    def get_export_queryset(self, request):
        """Возвращает товары для экспорта с загруженными категориями."""
        return Product.objects.select_related("category").order_by("id")


@admin.register(Order)
class OrderAdmin(ExportMixin, SimpleHistoryAdmin):
    """Настройки отображения, истории и экспорта заказов."""

    resource_class = OrderResource

    list_display = ("id", "product", "owner", "quantity")
    list_filter = ("owner",)

    def get_export_queryset(self, request):
        """Возвращает заказы с загруженными товарами и покупателями."""
        return Order.objects.select_related(
            "product", "owner"
        ).order_by("id")
