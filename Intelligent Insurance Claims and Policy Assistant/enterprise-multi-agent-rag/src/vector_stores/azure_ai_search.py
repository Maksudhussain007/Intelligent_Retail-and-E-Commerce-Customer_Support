"""Azure AI Search vector store adapter."""

from typing import Any

from src.core.exceptions import VectorStoreError
from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult


class AzureAISearchStore(BaseVectorStore):
    def __init__(self, endpoint: str = "", api_key: str = "") -> None:
        self.endpoint = endpoint
        self.api_key = api_key

    def upsert(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        if not self.endpoint or not self.api_key:
            raise VectorStoreError("Azure AI Search endpoint and key are required.")
        return [d.id for d in documents]

    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        if not self.endpoint or not self.api_key:
            raise VectorStoreError("Azure AI Search endpoint and key are required.")
        return []

    def delete(self, collection_name: str, ids: list[str] | None = None, filters: dict[str, Any] | None = None) -> None:
        pass

    def count(self, collection_name: str) -> int:
        return 0
