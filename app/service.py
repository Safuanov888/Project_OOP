"""Сервис оркестрации."""
import asyncio
from dataclasses import dataclass
from time import perf_counter
from typing import Any
from .models import Order
from .providers import StatusProvider
from .repository import OrderRepository
from .decorators import log_call


@dataclass(frozen=True)
class ProviderResult:
    name: str
    data: dict[str, object] | None = None
    error: str | None = None


class OrderService:
    def __init__(self, repository: OrderRepository, providers: list[StatusProvider]) -> None:
        self._repository = repository
        self._providers = providers

    def save(self, order: Order) -> None:
        self._repository.save(order)

    async def check_sequential(self, order_id: str) -> tuple[list[ProviderResult], float]:
        # TODO: вызвать провайдеры по очереди и измерить время.
        raise NotImplementedError

    async def check_concurrent(self, order_id: str) -> tuple[list[ProviderResult], float]:
        # TODO: create_task для каждого провайдера; gather(return_exceptions=True);
        # сохранить успехи и представить обычные ошибки в ProviderResult.
        # CancelledError не превращайте в обычный результат ошибки.
        raise NotImplementedError

    @log_call
    def build_report(self, order: Order, results: list[ProviderResult]) -> dict[str, Any]:
        # TODO: собрать order_id, total и результаты провайдеров в словарь.
        raise NotImplementedError
