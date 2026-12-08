"""High-level index operations coordinating vector store and keyword index."""

from typing import Any

from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult
from src.vector_stores.keyword_index import keyword_index


class IndexOperations:
    def __init__(self, store: BaseVectorStore) -> None:
        self.store = store

    def index_documents(self, collection_name: str, documents: list[VectorDocument]) -> list[str]:
        ids = self.store.upsert(collection_name, documents)
        keyword_index.add_documents(collection_name, documents)
        return ids

    def delete_documents(self, collection_name: str, ids: list[str]) -> None:
        self.store.delete(collection_name, ids=ids)
        keyword_index.delete_documents(collection_name, ids)

    def hybrid_search(
        self,
        collection_name: str,
        query_text: str,
        query_embedding: list[float],
        top_k: int = 10,
        filters: dict[str, Any] | None = None,
    ) -> list[VectorSearchResult]:
        sem = self.store.query(collection_name, query_embedding, top_k=top_k, filters=filters)
        kw = keyword_index.search(collection_name, query_text, top_k=top_k, filters=filters)
        rrf_scores: dict[str, float] = {}
        by_id: dict[str, VectorSearchResult] = {}
        for rank, item in enumerate(sem, start=1):
            rrf_scores[item.id] = rrf_scores.get(item.id, 0.0) + 1.0 / (60 + rank)
            by_id[item.id] = item
        for rank, item in enumerate(kw, start=1):
            rrf_scores[item.id] = rrf_scores.get(item.id, 0.0) + 1.0 / (60 + rank)
            by_id.setdefault(item.id, item)
        merged = [
            VectorSearchResult(
                id=doc_id,
                content=by_id[doc_id].content,
                score=score,
                metadata=by_id[doc_id].metadata,
            )
            for doc_id, score in rrf_scores.items()
        ]
        merged.sort(key=lambda r: r.score, reverse=True)
        return merged[:top_k]
