import unittest

from app.models import Money, Product, OrderItem, Order
from app.repository import InMemoryOrderRepository


class RepositoryTests(unittest.TestCase):
    def test_save_and_get_order(self) -> None:
        repository = InMemoryOrderRepository()

        order = Order("A-1")
        order.add_item(OrderItem(Product("Keyboard", Money(1000)), 1))
        order.add_item(OrderItem(Product("Mouse", Money(500)), 1))

        repository.save(order)

        self.assertEqual(repository.get("A-1"), order)
        self.assertIsNone(repository.get("Nothing"))


if __name__ == "__main__":
    unittest.main()
