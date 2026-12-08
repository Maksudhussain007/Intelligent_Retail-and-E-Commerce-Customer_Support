"""Embedding cache backed by CacheManager."""

from src.cache.cache_manager import CacheManager, cache_manager


class EmbeddingCache:
    def __init__(self, manager: CacheManager | None = None) -> None:
        self.manager = manager or cache_manager

    def get_embedding(self, tenant_id: str, model: str, text: str) -> list[float] | None:
        key = self.manager.scoped_key("emb", tenant_id, f"{model}:{text}")
        return self.manager.get(key)

    def set_embedding(self, tenant_id: str, model: str, text: str, vector: list[float]) -> None:
        key = self.manager.scoped_key("emb", tenant_id, f"{model}:{text}")
        self.manager.set(key, vector, ttl_seconds=86400)
