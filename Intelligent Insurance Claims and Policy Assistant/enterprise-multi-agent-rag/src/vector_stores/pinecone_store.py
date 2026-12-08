"""Pinecone vector store adapter (requires pinecone SDK & API key)."""

from typing import Any

from src.core.exceptions import VectorStoreError
from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult


class PineconeStore(BaseVectorStore):
    def __init__(self, api_key: str = "", index_name: str = "") -> None:
        self.api_key = api_key
        self.index_name = index_name

    def _index(self):
        if not self.api_key or not self.index_name:
            raise VectorStoreError("Pinecone API key and index name are required.")
        try:
            from pinecone import Pinecone

            pc = Pinecone(api_key=self.api_key)
            return pc.Index(self.index_name)
        except Exception as exc:
            raise VectorStoreError(f"Pinecone connection failed: {exc}") from exc

    def upsert(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        idx = self._index()
        vectors = [
            (d.id, d.embedding or [], {**d.metadata, "content": d.content}) for d in documents
        ]
        idx.upsert(vectors=vectors, namespace=collection_name)
        return [d.id for d in documents]

    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        idx = self._index()
        res = idx.query(
            vector=query_embedding,
            top_k=top_k,
            namespace=collection_name,
            filter=filters,
            include_metadata=True,
        )
        return [
            VectorSearchResult(
                id=m["id"],
                content=m.get("metadata", {}).get("content", ""),
                score=float(m.get("score", 0.0)),
                metadata=m.get("metadata", {}),
            )
            for m in res.get("matches", [])
        ]

    def delete(self, collection_name: str, ids: list[str] | None = None, filters: dict[str, Any] | None = None) -> None:
        idx = self._index()
        if ids:
            idx.delete(ids=ids, namespace=collection_name)

    def count(self, collection_name: str) -> int:
        stats = self._index().describe_index_stats()
        return int(stats.get("namespaces", {}).get(collection_name, {}).get("vector_count", 0))
