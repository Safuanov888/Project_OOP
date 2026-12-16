"""Декораторы."""

from functools import wraps
from typing import Any, Callable


def log_call(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # TODO: напечатать имя функции, вызвать её, сообщить об успехе,
        # вернуть исходный результат. Не забудьте сохранить исключения.
        print(f"Вызываем функцию: {func.__name__}")
        try:
            res = func(*args, **kwargs)
        except Exception:
            print(f"Функция {func.__name__} завершилась с ошибкой")
            raise
        print("Функция успешно выполнилась")
        return res

    return wrapper
