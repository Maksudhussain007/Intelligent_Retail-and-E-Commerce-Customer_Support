"""Base vector store abstraction and search result schema."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class VectorDocument:
    id: str
    content: str
    embedding: list[float] | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class VectorSearchResult:
    id: str
    content: str
    score: float
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseVectorStore(ABC):
    @abstractmethod
    def upsert(
        self,
        collection_name: str,
        documents: list[VectorDocument],
    ) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def query(
        self,
        collection_name: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        raise NotImplementedError

    @abstractmethod
    def delete(self, collection_name: str, ids: list[str] | None = None, filters: dict[str, Any] | None = None) -> None:
        raise NotImplementedError

    @abstractmethod
    def count(self, collection_name: str) -> int:
        raise NotImplementedError
