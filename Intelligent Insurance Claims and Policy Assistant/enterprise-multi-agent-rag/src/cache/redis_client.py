"""Redis client with automatic in-process memory fallback for local development."""

import json
import time
from typing import Any

from src.core.settings import get_settings


class RedisClient:
    def __init__(self) -> None:
        settings = get_settings()
        self._enabled = settings.REDIS_ENABLED
        self._url = settings.REDIS_URL
        self._client = None
        self._local: dict[str, tuple[str, float | None]] = {}

    def _get_redis(self):
        if not self._enabled:
            return None
        if self._client is None:
            try:
                import redis

                self._client = redis.Redis.from_url(self._url, decode_responses=True)
                self._client.ping()
            except Exception:
                self._client = None
        return self._client

    def get(self, key: str) -> Any | None:
        r = self._get_redis()
        if r is not None:
            val = r.get(key)
            return json.loads(val) if val is not None else None
        item = self._local.get(key)
        if item is None:
            return None
        raw, expires_at = item
        if expires_at is not None and time.time() > expires_at:
            self._local.pop(key, None)
            return None
        return json.loads(raw)

    def set(self, key: str, value: Any, ttl_seconds: int | None = 3600) -> None:
        serialized = json.dumps(value)
        r = self._get_redis()
        if r is not None:
            r.set(key, serialized, ex=ttl_seconds)
            return
        exp = (time.time() + ttl_seconds) if ttl_seconds else None
        self._local[key] = (serialized, exp)

    def delete(self, key: str) -> None:
        r = self._get_redis()
        if r is not None:
            r.delete(key)
            return
        self._local.pop(key, None)


redis_client = RedisClient()
