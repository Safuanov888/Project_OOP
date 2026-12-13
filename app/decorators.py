"""Декораторы."""
from functools import wraps
from typing import Any, Callable


def log_call(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # TODO: напечатать имя функции, вызвать её, сообщить об успехе,
        # вернуть исходный результат. Не забудьте сохранить исключения.
        return func(*args, **kwargs)
    return wrapper
