# packages/observability/metrics.py

import time
from typing import Dict, Any

from packages.observability.logger import get_logger

_logger = get_logger("metrics")


class MetricsCollector:
    """
    Lightweight in-process metrics collector.
    Designed for logging-based observability (can be replaced with Prometheus later).
    """

    def __init__(self):
        self.counters: Dict[str, int] = {}
        self.timings: Dict[str, list] = {}

    # --- Counters ---

    def increment(self, name: str, value: int = 1) -> None:
        self.counters[name] = self.counters.get(name, 0) + value

    def get_counter(self, name: str) -> int:
        return self.counters.get(name, 0)

    # --- Timings ---

    def record_timing(self, name: str, duration_ms: float) -> None:
        if name not in self.timings:
            self.timings[name] = []
        self.timings[name].append(duration_ms)

    def get_avg_timing(self, name: str) -> float:
        values = self.timings.get(name, [])
        if not values:
            return 0.0
        return sum(values) / len(values)

    # --- Export ---

    def snapshot(self) -> Dict[str, Any]:
        return {
            "counters": self.counters,
            "timings": {
                k: {
                    "count": len(v),
                    "avg_ms": sum(v) / len(v) if v else 0,
                }
                for k, v in self.timings.items()
            },
        }

    def log_snapshot(self) -> None:
        snapshot = self.snapshot()
        _logger.info(f"[METRICS] {snapshot}")


# Global singleton
metrics = MetricsCollector()


# --- Convenience helpers ---

def increment_counter(name: str, value: int = 1) -> None:
    metrics.increment(name, value)


def record_timing(name: str, start_time: float) -> None:
    duration_ms = (time.time() - start_time) * 1000
    metrics.record_timing(name, duration_ms)