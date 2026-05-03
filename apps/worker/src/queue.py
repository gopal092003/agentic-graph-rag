# apps/worker/src/queue.py

import json
import time
from typing import Any, Dict, Optional

from packages.cache.redis_client import redis_client
from packages.config.env import get_settings

_settings = get_settings()


class Queue:
    """
    Simple Redis-backed queue using list (LPUSH / BRPOP).
    """

    def __init__(self, name: Optional[str] = None) -> None:
        self.name = name or _settings.QUEUE_NAME

    def enqueue(self, job: Dict[str, Any]) -> None:
        """
        Push job into queue.
        """
        redis_client.client.lpush(self.name, json.dumps(job))

    def dequeue(self, timeout: int = 5) -> Optional[Dict[str, Any]]:
        """
        Blocking pop from queue.
        """
        result = redis_client.client.brpop(self.name, timeout=timeout)

        if not result:
            return None

        _, data = result

        try:
            return json.loads(data)
        except Exception:
            return None


# Singleton
queue = Queue()