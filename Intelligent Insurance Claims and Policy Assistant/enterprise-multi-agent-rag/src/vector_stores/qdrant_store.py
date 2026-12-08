"""Qdrant vector store adapter."""

from typing import Any

from src.core.exceptions import VectorStoreError
from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult


class QdrantStore(BaseVectorStore):
    def __init__(self, url: str = "http://localhost:6333") -> None:
        self.url = url

    def _client(self):
        try:
            from qdrant_client import QdrantClient

            return QdrantClient(url=self.url)
        except Exception as exc:
            raise VectorStoreError(f"Qdrant client unavailable: {exc}") from exc

    def upsert(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        from qdrant_client.models import PointStruct

        points = [
            PointStruct(id=d.id, vector=d.embedding or [], payload={**d.metadata, "content": d.content})
            for d in documents
        ]
        self._client().upsert(collection_name=collection_name, points=points)
        return [d.id for d in documents]

    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        hits = self._client().search(collection_name=collection_name, query_vector=query_embedding, limit=top_k)
        return [
            VectorSearchResult(
                id=str(h.id),
                content=(h.payload or {}).get("content", ""),
                score=float(h.score),
                metadata=h.payload or {},
            )
            for h in hits
        ]

    def delete(self, collection_name: str, ids: list[str] | None = None, filters: dict[str, Any] | None = None) -> None:
        if ids:
            self._client().delete(collection_name=collection_name, points_selector=ids)

    def count(self, collection_name: str) -> int:
        return int(self._client().count(collection_name=collection_name).count)
