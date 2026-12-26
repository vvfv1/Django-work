from django.conf import settings
from django.db import models
from simple_history.models import HistoricalRecords


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Название категории",
    )

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Product(models.Model):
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
        verbose_name="Максимум единиц в одном заказе",
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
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

    def __str__(self):
        return self.name


class Order(models.Model):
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
        return f"{self.product.name} — {self.quantity}"
