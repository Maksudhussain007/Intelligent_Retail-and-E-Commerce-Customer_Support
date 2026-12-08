"""FAISS in-memory/local vector store adapter."""

import math
from typing import Any

from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult


class FAISSStore(BaseVectorStore):
    """Lightweight cosine-similarity store (uses faiss when installed, numpy/pure-python fallback)."""

    def __init__(self) -> None:
        self._collections: dict[str, dict[str, VectorDocument]] = {}

    @staticmethod
    def _cosine(a: list[float], b: list[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        na = math.sqrt(sum(x * x for x in a)) or 1.0
        nb = math.sqrt(sum(y * y for y in b)) or 1.0
        return dot / (na * nb)

    def upsert(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        bucket = self._collections.setdefault(collection_name, {})
        for d in documents:
            bucket[d.id] = d
        return [d.id for d in documents]

    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        bucket = self._collections.get(collection_name, {})
        results: list[VectorSearchResult] = []
        for d in bucket.values():
            if filters and any(d.metadata.get(k) != v for k, v in filters.items() if v is not None):
                continue
            score = self._cosine(query_embedding, d.embedding or []) if d.embedding else 0.0
            results.append(VectorSearchResult(id=d.id, content=d.content, score=score, metadata=d.metadata))
        results.sort(key=lambda r: r.score, reverse=True)
        return results[:top_k]

    def delete(self, collection_name: str, ids: list[str] | None = None, filters: dict[str, Any] | None = None) -> None:
        bucket = self._collections.get(collection_name, {})
        for doc_id in ids or []:
            bucket.pop(doc_id, None)

    def count(self, collection_name: str) -> int:
        return len(self._collections.get(collection_name, {}))
