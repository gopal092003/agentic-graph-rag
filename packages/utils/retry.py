# packages/utils/retry.py

import time
from typing import Callable, Type, Tuple, Any, Optional


class RetryException(Exception):
    """Raised when all retry attempts fail."""
    pass


def retry(
    func: Callable,
    exceptions: Tuple[Type[Exception], ...] = (Exception,),
    max_attempts: int = 3,
    delay_seconds: float = 1.0,
    backoff_factor: float = 2.0,
    max_delay: Optional[float] = None,
    raise_last: bool = True,
) -> Any:
    """
    Retry a function with exponential backoff.

    Args:
        func: Function to execute
        exceptions: Exceptions to catch and retry
        max_attempts: Total attempts (including first)
        delay_seconds: Initial delay
        backoff_factor: Multiplier for delay
        max_delay: Max delay cap
        raise_last: Whether to raise last exception

    Returns:
        Function result

    Raises:
        RetryException or last exception
    """
    attempt = 0
    delay = delay_seconds
    last_exception: Optional[Exception] = None

    while attempt < max_attempts:
        try:
            return func()
        except exceptions as e:
            last_exception = e
            attempt += 1

            if attempt >= max_attempts:
                break

            time.sleep(delay)

            delay *= backoff_factor
            if max_delay is not None:
                delay = min(delay, max_delay)

    if raise_last and last_exception:
        raise last_exception

    raise RetryException(f"Failed after {max_attempts} attempts")


def retry_decorator(
    exceptions: Tuple[Type[Exception], ...] = (Exception,),
    max_attempts: int = 3,
    delay_seconds: float = 1.0,
    backoff_factor: float = 2.0,
    max_delay: Optional[float] = None,
):
    """
    Decorator version of retry.
    """

    def decorator(func: Callable):
        def wrapper(*args, **kwargs):
            return retry(
                lambda: func(*args, **kwargs),
                exceptions=exceptions,
                max_attempts=max_attempts,
                delay_seconds=delay_seconds,
                backoff_factor=backoff_factor,
                max_delay=max_delay,
            )

        return wrapper

    return decorator