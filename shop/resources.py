"""Ресурсы для экспорта товаров и заказов в Excel."""

from import_export import resources
from import_export.fields import Field

from .models import Order, Product


class ProductResource(resources.ModelResource):
    """Настраивает экспорт товаров с понятными заголовками."""

    id = Field(attribute="id", column_name="Номер товара")
    name = Field(attribute="name", column_name="Название товара")
    category = Field(
        attribute="category__name",
        column_name="Категория",
    )
    price = Field(attribute="price", column_name="Цена")
    max_per_order = Field(
        attribute="max_per_order",
        column_name="Лимит заказа",
    )
    wireless = Field(column_name="Беспроводной")
    in_stock = Field(column_name="Наличие")

    def dehydrate_wireless(self, product):
        """Преобразует значение беспроводного подключения в текст."""
        return "Да" if product.wireless else "Нет"

    def dehydrate_in_stock(self, product):
        """Преобразует наличие товара в понятную подпись."""
        return "В наличии" if product.in_stock else "Нет в наличии"

    class Meta:
        """Определяет модель и порядок полей экспорта."""

        model = Product
        fields = (
            "id",
            "name",
            "category",
            "price",
            "max_per_order",
            "wireless",
            "in_stock",
        )
        export_order = fields


class OrderResource(resources.ModelResource):
    """Настраивает экспорт заказов с данными покупателей."""

    id = Field(attribute="id", column_name="Номер заказа")
    product = Field(
        attribute="product__name",
        column_name="Товар",
    )
    owner = Field(
        attribute="owner__username",
        column_name="Покупатель",
    )
    quantity = Field(
        attribute="quantity",
        column_name="Количество",
    )

    class Meta:
        """Определяет модель и порядок полей экспорта."""

        model = Order
        fields = (
            "id",
            "product",
            "owner",
            "quantity",
        )
        export_order = fields
