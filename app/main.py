"""Точка входа. Запускайте после старта mock_api.py."""

import asyncio
import json
import httpx
from .models import Money, Product, OrderItem, Order
from .repository import InMemoryOrderRepository
from .providers import PaymentProvider, DeliveryProvider
from .service import OrderService

BASE_URL = "http://127.0.0.1:8000"


async def main() -> None:
    order = Order("ORD-001")
    order.add_item(OrderItem(Product("Keyboard", Money(7990)), 1))
    order.add_item(OrderItem(Product("Mouse", Money(2490)), 2))

    repository = InMemoryOrderRepository()
    providers = []
    async with httpx.AsyncClient(base_url=BASE_URL, timeout=5.0) as client:
        providers = [PaymentProvider(client), DeliveryProvider(client)]
        service = OrderService(repository, providers)
        service.save(order)

        sequential, sequential_time = await service.check_sequential(order.order_id)
        concurrent, concurrent_time = await service.check_concurrent(order.order_id)
        print(f"Sequential: {sequential_time:.2f}s")
        print(f"Concurrent: {concurrent_time:.2f}s")
        print(
            json.dumps(
                service.build_report(order, concurrent), ensure_ascii=False, indent=2
            )
        )

        # Демонстрация частичного отказа: оплата отвечает 503, доставка успешна.
        failing_service = OrderService(
            repository,
            [PaymentProvider(client, endpoint="/error"), DeliveryProvider(client)],
        )
        partial, _ = await failing_service.check_concurrent(order.order_id)
        print("Partial failure:")
        print(json.dumps([r.__dict__ for r in partial], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
