# packages/core/fault_tolerance/fallback.py

from typing import Callable, Any, List, Optional

from packages.observability.logger import get_logger

_logger = get_logger("fault_tolerance.fallback")


class FallbackError(Exception):
    """Raised when all fallback strategies fail."""
    pass


class FallbackManager:
    """
    Handles fallback execution strategies.
    """

    def __init__(self) -> None:
        pass

    def execute(
        self,
        primary: Callable[[], Any],
        fallbacks: Optional[List[Callable[[], Any]]] = None,
    ) -> Any:
        """
        Execute primary function, fallback to alternatives if it fails.

        Args:
            primary: main callable
            fallbacks: list of fallback callables

        Returns:
            result from first successful execution
        """
        try:
            return primary()
        except Exception as e:
            _logger.warning(f"Primary execution failed: {e}")

        if not fallbacks:
            raise FallbackError("No fallback strategies provided")

        last_exception: Optional[Exception] = None

        for i, fallback in enumerate(fallbacks):
            try:
                _logger.info(f"Trying fallback #{i + 1}")
                return fallback()
            except Exception as e:
                last_exception = e
                _logger.warning(f"Fallback #{i + 1} failed: {e}")

        raise FallbackError("All fallback strategies failed") from last_exception


# Singleton
fallback_manager = FallbackManager()