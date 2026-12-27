from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from import_export.admin import ExportMixin

from .resources import ProductResource, OrderResource
from .models import Category, Product, Order


class ProductInline(admin.TabularInline):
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
    list_display = ("id", "name")
    search_fields = ("name",)
    inlines = [ProductInline]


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
        return obj.price * obj.max_per_order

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
