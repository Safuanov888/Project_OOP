"""Минимальные тесты модели — дополните при необходимости."""
import unittest
from app.models import Money, Product, OrderItem, Order


class OrderModelTests(unittest.TestCase):
    def test_order_total(self) -> None:
        order = Order("A-1")
        order.add_item(OrderItem(Product("Keyboard", Money(1000)), 1))
        order.add_item(OrderItem(Product("Mouse", Money(500)), 2))
        self.assertEqual(order.total, Money(2000))

    def test_non_positive_quantity_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            OrderItem(Product("Mouse", Money(500)), 0)


if __name__ == "__main__":
    unittest.main()
