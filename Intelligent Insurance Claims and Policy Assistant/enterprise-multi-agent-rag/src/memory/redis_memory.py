"""Redis-backed memory adapter."""

from src.cache.redis_client import redis_client


class RedisMemory:
    def save_session(self, tenant_id: str, session_id: str, data: dict) -> None:
        redis_client.set(f"mem:{tenant_id}:{session_id}", data, ttl_seconds=3600)

    def load_session(self, tenant_id: str, session_id: str) -> dict | None:
        return redis_client.get(f"mem:{tenant_id}:{session_id}")
