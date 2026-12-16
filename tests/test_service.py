import unittest
import httpx

from app.providers import PaymentProvider, DeliveryProvider
from app.repository import InMemoryOrderRepository
from app.service import OrderService


class ServiceTests(unittest.IsolatedAsyncioTestCase):
    async def test_all_providers_success(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            if request.url.path == "/payment":
                return httpx.Response(200, json={"status": "paid"})
            return httpx.Response(200, json={"status": "in_transit"})

        transport = httpx.MockTransport(handler)

        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test"
        ) as client:
            service = OrderService(
                InMemoryOrderRepository(),
                [PaymentProvider(client), DeliveryProvider(client)]
            )

            results, _ = await service.check_concurrent("A-1")

        # Проверки на успешный ответ
        self.assertEqual(len(results), 2)

        self.assertIsNotNone(results[0].data)
        self.assertIsNone(results[0].error)

        self.assertIsNotNone(results[1].data)
        self.assertIsNone(results[1].error)

    async def test_partial_provider_failure(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            if request.url.path == "/payment":
                return httpx.Response(503)
            return httpx.Response(200, json={"status": "in_transit"})

        transport = httpx.MockTransport(handler)

        async with httpx.AsyncClient(
            transport=transport,
            base_url="http://test"
        ) as client:
            service = OrderService(
                InMemoryOrderRepository(),
                [PaymentProvider(client), DeliveryProvider(client)]
            )

            results, _ = await service.check_concurrent("A-1")

        # Проверки на частичный ответ
        self.assertEqual(len(results), 2)

        # Ошибка
        self.assertIsNone(results[0].data)
        self.assertIsNotNone(results[0].error)

        # Правильно
        self.assertIsNotNone(results[1].data)
        self.assertIsNone(results[1].error)
