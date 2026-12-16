"""Минимальные тесты модели — дополните при необходимости."""

import unittest
from app.models import Money, Product, OrderItem, Order


class MoneyTests(unittest.TestCase):
    def test_money_add(self) -> None:
        res = Money(1000) + Money(500)
        self.assertEqual(res, Money(1500))


class ProductTests(unittest.TestCase):
    def test_product_creation(self) -> None:
        product = Product("Keyboard", Money(1000))
        self.assertEqual(product.price, Money(1000))


class OrderTests(unittest.TestCase):
    def test_order_total(self) -> None:
        order = Order("A-1")
        order.add_item(OrderItem(Product("Keyboard", Money(1000)), 1))
        order.add_item(OrderItem(Product("Mouse", Money(500)), 2))
        self.assertEqual(order.total, Money(2000))


class OrderItemTests(unittest.TestCase):
    def test_non_positive_quantity_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            OrderItem(Product("Mouse", Money(500)), 0)


if __name__ == "__main__":
    unittest.main()
