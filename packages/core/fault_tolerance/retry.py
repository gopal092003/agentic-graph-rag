# packages/core/fault_tolerance/retry.py

from typing import Callable, Type, Tuple, Any, Optional
import time

from packages.observability.logger import get_logger

_logger = get_logger("fault_tolerance.retry")


class RetryError(Exception):
    """Raised when retry attempts are exhausted."""
    pass


class RetryPolicy:
    """
    Configurable retry policy with exponential backoff.
    """

    def __init__(
        self,
        max_attempts: int = 3,
        delay_seconds: float = 1.0,
        backoff_factor: float = 2.0,
        max_delay: Optional[float] = None,
        exceptions: Tuple[Type[Exception], ...] = (Exception,),
    ) -> None:
        if max_attempts <= 0:
            raise ValueError("max_attempts must be > 0")

        self.max_attempts = max_attempts
        self.delay_seconds = delay_seconds
        self.backoff_factor = backoff_factor
        self.max_delay = max_delay
        self.exceptions = exceptions


def retry(
    func: Callable,
    policy: Optional[RetryPolicy] = None,
) -> Any:
    """
    Execute a function with retry policy.

    Args:
        func: Callable with no arguments
        policy: RetryPolicy

    Returns:
        Function result
    """
    policy = policy or RetryPolicy()

    attempt = 0
    delay = policy.delay_seconds
    last_exception: Optional[Exception] = None

    while attempt < policy.max_attempts:
        try:
            return func()
        except policy.exceptions as e:
            last_exception = e
            attempt += 1

            _logger.warning(
                f"Retry attempt {attempt}/{policy.max_attempts} failed: {e}"
            )

            if attempt >= policy.max_attempts:
                break

            time.sleep(delay)

            delay *= policy.backoff_factor
            if policy.max_delay is not None:
                delay = min(delay, policy.max_delay)

    raise RetryError(
        f"Function failed after {policy.max_attempts} attempts"
    ) from last_exception


def retry_call(
    func: Callable,
    *args,
    policy: Optional[RetryPolicy] = None,
    **kwargs,
) -> Any:
    """
    Retry wrapper for functions with arguments.
    """

    return retry(lambda: func(*args, **kwargs), policy=policy)


def retry_decorator(
    policy: Optional[RetryPolicy] = None,
):
    """
    Decorator for retrying functions.
    """

    def decorator(func: Callable):
        def wrapper(*args, **kwargs):
            return retry_call(func, *args, policy=policy, **kwargs)

        return wrapper

    return decorator