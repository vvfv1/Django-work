from import_export import resources
from .models import Product, Order


class ProductResource(resources.ModelResource):
    def dehydrate_wireless(self, product):
        return "Да" if product.wireless else "Нет"

    def dehydrate_in_stock(self, product):
        return "В наличии" if product.in_stock else "Нет в наличии"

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