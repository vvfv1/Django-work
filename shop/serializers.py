from rest_framework import serializers

from .models import Category, Product, Order


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "category",
            "max_per_order",
            "price",
            "wireless",
            "in_stock",
        ]


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "category",
            "max_per_order",
            "price",
            "wireless",
            "in_stock",
        ]


class OrderSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Order
        fields = ["id", "product", "owner", "quantity"]

    def validate_quantity(self, value):
        if value < 1:
            raise serializers.ValidationError(
                "Количество должно быть не меньше 1."
            )
        return value

    def validate(self, attrs):
        product = attrs["product"]
        quantity = attrs["quantity"]

        if quantity > product.max_per_order:
            raise serializers.ValidationError({
                "quantity": (
                    f"Нельзя заказать больше "
                    f"{product.max_per_order} единиц этого товара."
                )
            })

        return attrs