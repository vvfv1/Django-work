from import_export import resources
from .models import Product, Order


class ProductResource(resources.ModelResource):
    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "category__name",
            "price",
            "max_per_order",
            "wireless",
            "in_stock",
        )
        export_order = fields


class OrderResource(resources.ModelResource):
    class Meta:
        model = Order
        fields = (
            "id",
            "product__name",
            "owner__username",
            "quantity",
        )
        export_order = fields