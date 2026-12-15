"""Модель предметной области. Заполните TODO."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    cents: int
    currency: str = "EUR"

    def __post_init__(self) -> None:
        # TODO: сумма неотрицательная, код валюты непустой.
        object.__setattr__(self, 'currency', self.currency.strip())
        if self.cents < 0:
            raise ValueError('Сумма должна быть неотрицательной')
        if not self.currency:
            raise ValueError('Валюта не должна быть пустой')

    def __add__(self, other: object) -> "Money":
        # TODO: для неподдерживаемого типа вернуть NotImplemented.
        # Для разных валют выбросить ValueError.
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError('Разные валюты')

        return Money(self.cents + other.cents, self.currency)

    def __str__(self) -> str:
        # TODO: например, "12.50 EUR".
        return f'{self.cents} {self.currency}'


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
        if self.quantity <= 0:
            raise ValueError('Количество должно быть положительным')

    @property
    def subtotal(self) -> Money:
        # TODO: сложить цену товара quantity раз.
        return Money(self.product.price.cents * self.quantity, self.product.price.currency)


class Order:
    def __init__(self, order_id: str) -> None:
        # TODO: проверить ID; создать внутренний список позиций.
        self._order_id = order_id
        if not isinstance(self.order_id, str):
            raise ValueError('ID должен быть строкой')

        self._items: list[OrderItem] = []

    @property
    def order_id(self) -> str:
        return self._order_id

    @property
    def items(self) -> tuple[OrderItem, ...]:
        # TODO: вернуть неизменяемое представление позиций.
        return tuple(self._items)

    @property
    def total(self) -> Money:
        # TODO: посчитать сумму позиций.
        s = Money(0)
        for i in self.items:
            s.cents += i.subtotal.cents
        return s

    def add_item(self, item: OrderItem) -> None:
        # TODO: добавить позицию.
        self._items.append(item)
