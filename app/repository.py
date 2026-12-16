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
        self._orders[order.order_id] = order

    def get(self, order_id: str) -> Order | None:
        # TODO: вернуть заказ или None.
        if order_id in self._orders:
            return self._orders[order_id]
        else:
            return None
