"""Tenant and permission-scoped cache manager."""

from typing import Any

from src.cache.redis_client import RedisClient, redis_client
from src.utils.hashing_utils import sha256_text


class CacheManager:
    def __init__(self, backend: RedisClient | None = None) -> None:
        self.backend = backend or redis_client

    @staticmethod
    def scoped_key(
        namespace: str,
        tenant_id: str,
        raw_key: str,
        permission_scope: str = "default",
    ) -> str:
        digest = sha256_text(f"{tenant_id}:{permission_scope}:{raw_key}")
        return f"{namespace}:{tenant_id}:{digest}"

    def get(self, key: str) -> Any | None:
        return self.backend.get(key)

    def set(self, key: str, value: Any, ttl_seconds: int = 1800) -> None:
        self.backend.set(key, value, ttl_seconds=ttl_seconds)

    def delete(self, key: str) -> None:
        self.backend.delete(key)


cache_manager = CacheManager()
