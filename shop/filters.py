import django_filters

from .models import Product


class ProductFilter(django_filters.FilterSet):
    category = django_filters.NumberFilter(
        field_name="category_id",
    )
    price_max = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="lte",
    )
    wireless = django_filters.BooleanFilter(
        field_name="wireless",
    )
    in_stock = django_filters.BooleanFilter(
        field_name="in_stock",
    )
    min_limit = django_filters.NumberFilter(
        field_name="max_per_order",
        lookup_expr="gte",
    )

    class Meta:
        model = Product
        fields = [
            "category",
            "price_max",
            "wireless",
            "in_stock",
            "min_limit",
        ]