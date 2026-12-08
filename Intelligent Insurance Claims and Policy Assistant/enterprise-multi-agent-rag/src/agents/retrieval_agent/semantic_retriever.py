"""Semantic, keyword, hybrid, multi-query, metadata, parent-doc, self-query, graph retrievers."""

from typing import Any

from src.embeddings.base_embedding import BaseEmbedding
from src.embeddings.embedding_factory import EmbeddingFactory
from src.vector_stores.base_vector_store import BaseVectorStore, VectorSearchResult
from src.vector_stores.chromadb_store import ChromaDBStore
from src.vector_stores.collection_manager import CollectionManager
from src.vector_stores.index_operations import IndexOperations
from src.vector_stores.keyword_index import keyword_index
from src.vector_stores.metadata_filters import build_policy_scope_filter


class SemanticRetriever:
    def __init__(self, store: BaseVectorStore | None = None, embedder: BaseEmbedding | None = None) -> None:
        self.store = store or ChromaDBStore()
        self.embedder = embedder or EmbeddingFactory.create()
        self.collections = CollectionManager()

    def retrieve(self, tenant_id: str, query: str, top_k: int = 10, filters: dict[str, Any] | None = None) -> list[VectorSearchResult]:
        col = self.collections.collection_for_tenant(tenant_id)
        qv = self.embedder.embed_query(query)
        return self.store.query(col, qv, top_k=top_k, filters=filters)


class KeywordRetriever:
    def __init__(self) -> None:
        self.collections = CollectionManager()

    def retrieve(self, tenant_id: str, query: str, top_k: int = 10, filters: dict[str, Any] | None = None) -> list[VectorSearchResult]:
        col = self.collections.collection_for_tenant(tenant_id)
        return keyword_index.search(col, query, top_k=top_k, filters=filters)


class HybridRetriever:
    def __init__(self, store: BaseVectorStore | None = None, embedder: BaseEmbedding | None = None) -> None:
        self.store = store or ChromaDBStore()
        self.embedder = embedder or EmbeddingFactory.create()
        self.ops = IndexOperations(self.store)
        self.collections = CollectionManager()

    def retrieve(self, tenant_id: str, query: str, top_k: int = 10, filters: dict[str, Any] | None = None) -> list[VectorSearchResult]:
        col = self.collections.collection_for_tenant(tenant_id)
        qv = self.embedder.embed_query(query)
        return self.ops.hybrid_search(col, query, qv, top_k=top_k, filters=filters)


class MultiQueryRetriever:
    def __init__(self, hybrid: HybridRetriever) -> None:
        self.hybrid = hybrid

    def retrieve(self, tenant_id: str, queries: list[str], top_k: int = 10, filters: dict[str, Any] | None = None) -> list[VectorSearchResult]:
        seen: dict[str, VectorSearchResult] = {}
        for q in queries:
            for item in self.hybrid.retrieve(tenant_id, q, top_k=top_k, filters=filters):
                if item.id not in seen or item.score > seen[item.id].score:
                    seen[item.id] = item
        res = list(seen.values())
        res.sort(key=lambda r: r.score, reverse=True)
        return res[:top_k]


class MetadataRetriever:
    def __init__(self, semantic: SemanticRetriever) -> None:
        self.semantic = semantic

    def retrieve_by_role(self, tenant_id: str, query: str, chunk_role: str, policy_id: str | None = None, top_k: int = 5) -> list[VectorSearchResult]:
        filters = build_policy_scope_filter(tenant_id, policy_id=policy_id, chunk_role=chunk_role)
        return self.semantic.retrieve(tenant_id, query, top_k=top_k, filters=filters)


class ParentDocumentRetriever:
    def expand_parents(self, results: list[VectorSearchResult]) -> list[VectorSearchResult]:
        for r in results:
            if "parent_content" in r.metadata:
                r.content = r.metadata["parent_content"]
        return results


class SelfQueryRetriever:
    def extract_filters(self, query: str, base_filters: dict[str, Any]) -> dict[str, Any]:
        q = query.lower()
        filters = dict(base_filters)
        if "exclusion" in q or "excluded" in q:
            filters["chunk_role"] = "exclusion"
        return filters


class GraphRetriever:
    def retrieve_related(self, tenant_id: str, policy_id: str | None) -> list[dict[str, Any]]:
        return []


class RetrievalStrategySelector:
    def select(self, query_type: str, multi_query: bool = False) -> str:
        if multi_query:
            return "multi_query"
        return "hybrid"
