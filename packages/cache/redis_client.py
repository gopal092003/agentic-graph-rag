# packages/cache/redis_client.py

from typing import Optional

import redis

from packages.config.env import get_settings

_settings = get_settings()


class RedisClient:
    """
    Thin Redis wrapper for cache + queue usage.
    Uses a single shared connection pool.
    """

    def __init__(self) -> None:
        self._client: Optional[redis.Redis] = None

    def connect(self) -> redis.Redis:
        if self._client is None:
            self._client = redis.Redis.from_url(
                _settings.REDIS_URL,
                decode_responses=True,
            )
        return self._client

    @property
    def client(self) -> redis.Redis:
        return self.connect()

    # --- Basic ops ---

    def get(self, key: str) -> Optional[str]:
        return self.client.get(key)

    def set(
        self,
        key: str,
        value: str,
        ttl_seconds: Optional[int] = None,
    ) -> bool:
        return self.client.set(name=key, value=value, ex=ttl_seconds)

    def delete(self, key: str) -> int:
        return self.client.delete(key)

    def exists(self, key: str) -> bool:
        return bool(self.client.exists(key))

    # --- Hash ops ---

    def hget(self, name: str, key: str) -> Optional[str]:
        return self.client.hget(name, key)

    def hset(self, name: str, key: str, value: str) -> int:
        return self.client.hset(name, key, value)

    def hgetall(self, name: str):
        return self.client.hgetall(name)


# Singleton
redis_client = RedisClient()