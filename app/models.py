"""Модель предметной области. Заполните TODO."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    cents: int
    currency: str = "EUR"

    def __post_init__(self) -> None:
        # TODO: сумма неотрицательная, код валюты непустой.
        object.__setattr__(self, "currency", self.currency.strip())
        if type(self.cents) != int:
            raise TypeError("Центы должны быть целым числом")
        if self.cents < 0:
            raise ValueError("Сумма должна быть неотрицательной")
        if not self.currency:
            raise ValueError("Валюта не должна быть пустой")

    def __add__(self, other: object) -> Money:
        # TODO: для неподдерживаемого типа вернуть NotImplemented.
        # Для разных валют выбросить ValueError.
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError("Разные валюты")

        return Money(self.cents + other.cents, self.currency)

    def __str__(self) -> str:
        # TODO: например, "12.50 EUR".
        return f"{self.cents / 100:.2f} {self.currency}"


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
        if type(self.quantity) != int:
            raise TypeError("Количество должно быть целым типом")
        if self.quantity <= 0:
            raise ValueError("Количество должно быть положительным")

    @property
    def subtotal(self) -> Money:
        # TODO: сложить цену товара quantity раз.
        return Money(
            self.product.price.cents * self.quantity, self.product.price.currency
        )


class Order:
    def __init__(self, order_id: str) -> None:
        # TODO: проверить ID; создать внутренний список позиций.
        if not isinstance(order_id, str):
            raise TypeError("ID должен быть строкой")
        if not order_id.strip():
            raise ValueError("ID не должен быть пустым")
        self._order_id = order_id.strip()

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
        if len(self.items) < 2:
            raise ValueError("Заказ должен содержать минимум 2 позиции")
        s = Money(0)
        for i in self.items:
            s += i.subtotal
        return s

    def add_item(self, item: OrderItem) -> None:
        # TODO: добавить позицию.
        if not isinstance(item, OrderItem):
            raise TypeError("Неправильный тип у item")
        self._items.append(item)
