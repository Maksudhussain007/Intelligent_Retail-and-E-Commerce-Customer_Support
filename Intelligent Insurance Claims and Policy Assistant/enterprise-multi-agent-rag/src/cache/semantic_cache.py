"""Semantic cache checking normalized query similarity per tenant + permission scope."""

import math
from typing import Any

from src.embeddings.base_embedding import BaseEmbedding
from src.embeddings.sentence_transformer import SentenceTransformerEmbedding


class SemanticCache:
    def __init__(self, embedder: BaseEmbedding | None = None, similarity_threshold: float = 0.92) -> None:
        self.embedder = embedder or SentenceTransformerEmbedding()
        self.similarity_threshold = similarity_threshold
        self._entries: dict[str, list[tuple[list[float], dict[str, Any]]]] = {}

    @staticmethod
    def _cosine(a: list[float], b: list[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        na = math.sqrt(sum(x * x for x in a)) or 1.0
        nb = math.sqrt(sum(y * y for y in b)) or 1.0
        return dot / (na * nb)

    def lookup(self, tenant_id: str, permission_scope: str, query: str) -> dict[str, Any] | None:
        bucket_key = f"{tenant_id}:{permission_scope}"
        entries = self._entries.get(bucket_key, [])
        if not entries:
            return None
        qv = self.embedder.embed_query(query)
        for vec, payload in entries:
            if self._cosine(qv, vec) >= self.similarity_threshold:
                return payload
        return None

    def store(self, tenant_id: str, permission_scope: str, query: str, payload: dict[str, Any]) -> None:
        bucket_key = f"{tenant_id}:{permission_scope}"
        qv = self.embedder.embed_query(query)
        self._entries.setdefault(bucket_key, []).append((qv, payload))
