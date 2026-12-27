"""Декораторы логирования, подсчёта вызовов и повторного запуска."""

import functools
import logging
from typing import Any, Callable, TypeVar


logger = logging.getLogger("culinarycli")


F = TypeVar("F", bound=Callable[..., Any])


def log_calls(func: F) -> F:
    """Печатает имя функции, аргументы и результат её вызова."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("Вызов %s с аргументами %s", func.__name__, args)
        result = func(*args, **kwargs)
        logger.debug("Результат %s: %s", func.__name__, result)
        return result

    return wrapper  # type: ignore[return-value]


def count_calls(func: F) -> F:
    """Считает количество вызовов декорированной функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1  # type: ignore[attr-defined]
        return func(*args, **kwargs)

    wrapper.call_count = 0  # type: ignore[attr-defined]
    return wrapper  # type: ignore[return-value]


def retry(times: int = 3) -> Callable[[F], F]:
    """Повторяет вызов функции при исключении, не более times раз."""

    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise

        return wrapper  # type: ignore[return-value]

    return decorator
