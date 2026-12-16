import unittest
import httpx

from app.providers import PaymentProvider


class ProviderTests(unittest.IsolatedAsyncioTestCase):
    async def test_provider_success(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, json={"status": "paid"})

        transport = httpx.MockTransport(handler)

        async with httpx.AsyncClient(
            transport=transport, base_url="http://test"
        ) as client:
            provider = PaymentProvider(client)
            result = await provider.check("A-1")

        self.assertEqual(result["status"], "paid")


if __name__ == "__main__":
    unittest.main()
