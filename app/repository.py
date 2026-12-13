"""Простой репозиторий заказа."""
from typing import Protocol
from .models import Order


class OrderRepository(Protocol):
    def save(self, order: Order) -> None: ...


class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._orders: dict[str, Order] = {}

    def save(self, order: Order) -> None:
        # TODO: сохранить по order.order_id.
        raise NotImplementedError

    def get(self, order_id: str) -> Order | None:
        # TODO: вернуть заказ или None.
        raise NotImplementedError
