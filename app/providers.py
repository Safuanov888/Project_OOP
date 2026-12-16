"""HTTP-провайдеры статуса."""

from abc import ABC, abstractmethod
import httpx


class StatusProvider(ABC):
    name: str = "provider"
    endpoint: str = "/"

    def __init__(self, client: httpx.AsyncClient, endpoint: str | None = None) -> None:
        self._client: httpx.AsyncClient = client
        self._endpoint: str = endpoint or self.endpoint

    async def _get_json(self, order_id: str) -> dict[str, object]:
        # TODO: GET-запрос с order_id, raise_for_status(), response.json().
        response = await self._client.get(self._endpoint, params={"order_id": order_id})
        response.raise_for_status()
        return response.json()

    @abstractmethod
    async def check(self, order_id: str) -> dict[str, object]:
        """Получить статус; реализуется конкретным провайдером."""
        pass


class PaymentProvider(StatusProvider):
    name = "payment"
    endpoint = "/payment"

    async def check(self, order_id: str) -> dict[str, object]:
        # TODO: получить данные через _get_json().
        return await self._get_json(order_id)


class DeliveryProvider(StatusProvider):
    name = "delivery"
    endpoint = "/delivery"

    async def check(self, order_id: str) -> dict[str, object]:
        # TODO: получить данные через _get_json().
        return await self._get_json(order_id)
