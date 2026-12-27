"""Сериализаторы API для категорий, товаров и заказов."""

from rest_framework import serializers

from .models import Category, Order, Product


class CategorySerializer(serializers.ModelSerializer):
    """Преобразует категории для API."""

    class Meta:
        model = Category
        fields = ["id", "name"]


class ProductSerializer(serializers.ModelSerializer):
    """Преобразует товары для чтения через API."""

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
    """Проверяет и преобразует данные для создания товара."""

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
    """Преобразует заказы и проверяет допустимое количество."""

    owner = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Order
        fields = ["id", "product", "owner", "quantity"]

    def validate_quantity(self, value):
        """Проверяет, что количество товара не меньше единицы."""
        if value < 1:
            raise serializers.ValidationError(
                "Количество должно быть не меньше 1."
            )
        return value

    def validate(self, attrs):
        """Проверяет индивидуальный лимит заказа выбранного товара."""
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
