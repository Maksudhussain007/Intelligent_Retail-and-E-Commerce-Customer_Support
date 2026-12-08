"""Retrieval cache keyed by tenant and user document permissions."""

from typing import Any

from src.cache.cache_manager import CacheManager, cache_manager


class RetrievalCache:
    def __init__(self, manager: CacheManager | None = None) -> None:
        self.manager = manager or cache_manager

    def get_results(self, tenant_id: str, permission_scope: str, query: str) -> list[dict[str, Any]] | None:
        key = self.manager.scoped_key("ret", tenant_id, query, permission_scope=permission_scope)
        return self.manager.get(key)

    def set_results(
        self, tenant_id: str, permission_scope: str, query: str, results: list[dict[str, Any]]
    ) -> None:
        key = self.manager.scoped_key("ret", tenant_id, query, permission_scope=permission_scope)
        self.manager.set(key, results, ttl_seconds=600)
