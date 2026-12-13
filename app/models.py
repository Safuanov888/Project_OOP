"""Модель предметной области. Заполните TODO."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    cents: int
    currency: str = "EUR"

    def __post_init__(self) -> None:
        # TODO: сумма неотрицательная, код валюты непустой.
        pass

    def __add__(self, other: object) -> "Money":
        # TODO: для неподдерживаемого типа вернуть NotImplemented.
        # Для разных валют выбросить ValueError.
        raise NotImplementedError

    def __str__(self) -> str:
        # TODO: например, "12.50 EUR".
        raise NotImplementedError


@dataclass(frozen=True)
class Product:
    name: str
    price: Money


@dataclass(frozen=True)
class OrderItem:
    product: Product
    quantity: int

    def __post_init__(self) -> None:
        # TODO: quantity > 0.
        pass

    @property
    def subtotal(self) -> Money:
        # TODO: сложить цену товара quantity раз.
        raise NotImplementedError


class Order:
    def __init__(self, order_id: str) -> None:
        # TODO: проверить ID; создать внутренний список позиций.
        self._order_id = order_id
        self._items: list[OrderItem] = []

    @property
    def order_id(self) -> str:
        return self._order_id

    @property
    def items(self) -> tuple[OrderItem, ...]:
        # TODO: вернуть неизменяемое представление позиций.
        raise NotImplementedError

    @property
    def total(self) -> Money:
        # TODO: посчитать сумму позиций.
        raise NotImplementedError

    def add_item(self, item: OrderItem) -> None:
        # TODO: добавить позицию.
        raise NotImplementedError
