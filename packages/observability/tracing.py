# packages/observability/tracing.py

import time
import uuid
from contextlib import contextmanager
from typing import Dict, Optional, Any

from packages.config.env import get_settings
from packages.observability.logger import get_logger

_settings = get_settings()
_logger = get_logger("tracing")


class Trace:
    """
    Simple trace object to track execution spans.
    """

    def __init__(self, name: str, metadata: Optional[Dict[str, Any]] = None):
        self.trace_id: str = str(uuid.uuid4())
        self.name: str = name
        self.metadata: Dict[str, Any] = metadata or {}
        self.start_time: float = time.time()
        self.end_time: Optional[float] = None

    def finish(self) -> None:
        self.end_time = time.time()

    @property
    def duration_ms(self) -> Optional[int]:
        if self.end_time is None:
            return None
        return int((self.end_time - self.start_time) * 1000)


@contextmanager
def trace(name: str, metadata: Optional[Dict[str, Any]] = None):
    """
    Context manager for tracing execution blocks.

    Usage:
        with trace("retrieval"):
            ...
    """
    if not _settings.ENABLE_TRACING:
        yield None
        return

    t = Trace(name=name, metadata=metadata)

    try:
        yield t
    finally:
        t.finish()
        _logger.info(
            f"[TRACE] name={t.name} trace_id={t.trace_id} duration_ms={t.duration_ms} metadata={t.metadata}"
        )