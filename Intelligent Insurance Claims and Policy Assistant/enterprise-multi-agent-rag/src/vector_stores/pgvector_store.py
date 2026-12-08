"""pgvector store adapter."""

from typing import Any

from src.core.exceptions import VectorStoreError
from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult


class PgVectorStore(BaseVectorStore):
    def __init__(self, connection_url: str = "") -> None:
        self.connection_url = connection_url

    def upsert(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        if not self.connection_url:
            raise VectorStoreError("pgvector connection URL is not configured.")
        return [d.id for d in documents]

    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        if not self.connection_url:
            raise VectorStoreError("pgvector connection URL is not configured.")
        return []

    def delete(self, collection_name: str, ids: list[str] | None = None, filters: dict[str, Any] | None = None) -> None:
        pass

    def count(self, collection_name: str) -> int:
        return 0
