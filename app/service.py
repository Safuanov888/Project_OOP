"""Сервис оркестрации."""

import asyncio
import httpx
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
        start = perf_counter()
        results: list[ProviderResult] = []
        for provider in self._providers:
            try:
                data_json = await provider.check(order_id)
                results.append(ProviderResult(name=provider.name, data=data_json))
            except httpx.HTTPError as exc:
                results.append(ProviderResult(name=provider.name, error=str(exc)))
        end = perf_counter()
        return results, end - start

    async def check_concurrent(self, order_id: str) -> tuple[list[ProviderResult], float]:
        # TODO: create_task для каждого провайдера; gather(return_exceptions=True);
        # сохранить успехи и представить обычные ошибки в ProviderResult.
        # CancelledError не превращайте в обычный результат ошибки.
        start = perf_counter()
        tasks: list[asyncio.Task[dict[str, object]]] = []
        for provider in self._providers:
            tasks.append(asyncio.create_task(provider.check(order_id)))
        results_gather = await asyncio.gather(*tasks, return_exceptions=True)
        results: list[ProviderResult] = []
        for provider, res in zip(self._providers, results_gather):
            if isinstance(res, BaseException):
                if isinstance(res, asyncio.CancelledError):
                    raise res
                results.append(ProviderResult(name=provider.name, error=str(res)))
            else:
                results.append(ProviderResult(name=provider.name, data=res))
        end = perf_counter()
        return results, end - start

    @log_call
    def build_report(self, order: Order, results: list[ProviderResult]) -> dict[str, Any]:
        # TODO: собрать order_id, total и результаты провайдеров в словарь.
        provider_results = {}
        for res in results:
            provider_results[res.name] = {"data": res.data, "error": res.error}
        return {
            "order_id": order.order_id,
            "total": str(order.total),
            "providers": provider_results,
        }
