# packages/cache/query_cache.py

import json
from typing import Any, Optional, Dict

from packages.cache.redis_client import redis_client
from packages.config.constants import CACHE_NAMESPACE_QUERY, CACHE_TTL_SECONDS
from packages.utils.helpers import hash_text


class QueryCache:
    """
    Cache layer for query → response mapping.
    Uses Redis as backend.
    """

    def _build_key(self, query: str, namespace: Optional[str] = None) -> str:
        """
        Build deterministic cache key.
        """
        ns = namespace or CACHE_NAMESPACE_QUERY
        return f"{ns}:{hash_text(query)}"

    def get(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve cached result for query.
        """
        key = self._build_key(query)

        value = redis_client.get(key)
        if not value:
            return None

        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return None

    def set(
        self,
        query: str,
        result: Dict[str, Any],
        ttl_seconds: Optional[int] = None,
    ) -> None:
        """
        Store query result in cache.
        """
        key = self._build_key(query)

        ttl = ttl_seconds if ttl_seconds is not None else CACHE_TTL_SECONDS

        redis_client.set(
            key=key,
            value=json.dumps(result),
            ttl_seconds=ttl,
        )

    def delete(self, query: str) -> None:
        """
        Remove cached entry.
        """
        key = self._build_key(query)
        redis_client.delete(key)

    def exists(self, query: str) -> bool:
        """
        Check if cache exists.
        """
        key = self._build_key(query)
        return redis_client.exists(key)


# Singleton
query_cache = QueryCache()