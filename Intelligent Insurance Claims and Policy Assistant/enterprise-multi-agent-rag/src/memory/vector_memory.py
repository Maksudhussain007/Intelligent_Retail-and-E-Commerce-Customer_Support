"""Vector memory for retrieving similar prior Q&A snippets."""

from src.cache.semantic_cache import SemanticCache


class VectorMemory:
    def __init__(self) -> None:
        self._cache = SemanticCache(similarity_threshold=0.88)

    def remember(self, tenant_id: str, scope: str, query: str, answer: str) -> None:
        self._cache.store(tenant_id, scope, query, {"answer": answer})

    def recall(self, tenant_id: str, scope: str, query: str) -> str | None:
        hit = self._cache.lookup(tenant_id, scope, query)
        return hit.get("answer") if hit else None
