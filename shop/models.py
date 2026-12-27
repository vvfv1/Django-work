"""Модели каталога товаров и заказов интернет-магазина."""

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from simple_history.models import HistoricalRecords


class Category(models.Model):
    """Категория товаров."""

    name = models.CharField(
        max_length=100,
        verbose_name="Название категории",
    )

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        """Возвращает название категории."""
        return self.name


class Product(models.Model):
    """Товар с характеристиками, ценой и ограничениями заказа."""

    name = models.CharField(
        max_length=200,
        verbose_name="Название товара",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Категория",
    )
    max_per_order = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="Максимум единиц в одном заказе",
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        verbose_name="Цена",
    )
    wireless = models.BooleanField(
        default=False,
        verbose_name="Беспроводной",
    )
    in_stock = models.BooleanField(
        default=True,
        verbose_name="В наличии",
    )
    history = HistoricalRecords()

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(max_per_order__gte=1),
                name="product_max_per_order_gte_1",
            ),
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name="product_price_gt_0",
            ),
        ]

    def __str__(self):
        """Возвращает название товара."""
        return self.name


class Order(models.Model):
    """Заказ покупателя с выбранным товаром и количеством."""

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="orders",
        verbose_name="Товар",
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
        verbose_name="Покупатель",
    )
    quantity = models.PositiveIntegerField(
        verbose_name="Количество",
    )
    history = HistoricalRecords()

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self):
        """Возвращает краткое описание заказа."""
        return f"{self.product.name} — {self.quantity}"
