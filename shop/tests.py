"""API-тесты создания заказов и проверки прав доступа."""

from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Order, Product


User = get_user_model()


class OrderAPITests(APITestCase):
    """Проверяет создание заказов и доступ пользователей к ним."""

    def setUp(self):
        """Создаёт пользователей, категорию и тестовые товары."""
        self.user = User.objects.create_user(
            username="buyer1",
            password="testpass123",
        )
        self.user2 = User.objects.create_user(
            username="buyer2",
            password="testpass123",
        )

        self.category = Category.objects.create(
            name="Клавиатуры",
        )

        self.product_limit_1 = Product.objects.create(
            name="Товар с лимитом 1",
            category=self.category,
            max_per_order=1,
            price=Decimal("1000.00"),
        )

        self.product_limit_4 = Product.objects.create(
            name="Товар с лимитом 4",
            category=self.category,
            max_per_order=4,
            price=Decimal("2000.00"),
        )

    def test_create_order_success(self):
        """Корректный POST создаёт заказ с правильным владельцем."""
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            "/api/orders/",
            {
                "product": self.product_limit_4.id,
                "quantity": 4,
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)

        order = Order.objects.get()
        self.assertEqual(order.owner, self.user)
        self.assertEqual(order.product, self.product_limit_4)
        self.assertEqual(order.quantity, 4)

    def test_product_specific_limit(self):
        """Лимит заказа зависит от выбранного товара."""
        self.client.force_authenticate(user=self.user)

        # Для товара с лимитом 1 заказ двух единиц запрещён.
        response_bad = self.client.post(
            "/api/orders/",
            {
                "product": self.product_limit_1.id,
                "quantity": 2,
            },
            format="json",
        )

        self.assertEqual(
            response_bad.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn("quantity", response_bad.data)
        self.assertEqual(Order.objects.count(), 0)

        # Для товара с лимитом 4 заказ двух единиц разрешён.
        response_ok = self.client.post(
            "/api/orders/",
            {
                "product": self.product_limit_4.id,
                "quantity": 2,
            },
            format="json",
        )

        self.assertEqual(
            response_ok.status_code,
            status.HTTP_201_CREATED,
        )
        self.assertEqual(Order.objects.count(), 1)

        order = Order.objects.get()
        self.assertEqual(order.product, self.product_limit_4)
        self.assertEqual(order.quantity, 2)

    def test_create_order_without_authentication(self):
        """Неавторизованный пользователь не может создать заказ."""
        response = self.client.post(
            "/api/orders/",
            {
                "product": self.product_limit_4.id,
                "quantity": 2,
            },
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
        )
        self.assertEqual(Order.objects.count(), 0)

    def test_user_sees_only_own_orders(self):
        """Пользователь видит только собственные заказы."""
        own_order = Order.objects.create(
            product=self.product_limit_4,
            owner=self.user,
            quantity=2,
        )

        other_order = Order.objects.create(
            product=self.product_limit_1,
            owner=self.user2,
            quantity=1,
        )

        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/orders/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        orders_data = (
            response.data["results"]
            if isinstance(response.data, dict)
            else response.data
        )

        self.assertEqual(len(orders_data), 1)
        self.assertEqual(orders_data[0]["id"], own_order.id)
        self.assertNotEqual(orders_data[0]["id"], other_order.id)

        # В базе по-прежнему находятся оба заказа.
        self.assertEqual(Order.objects.count(), 2)
