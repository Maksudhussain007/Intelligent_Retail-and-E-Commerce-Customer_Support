"""Vector, keyword, document, metadata, citation, and graph search tools."""

from typing import Any

from src.embeddings.embedding_factory import EmbeddingFactory
from src.tools.base_tool import BaseTool
from src.vector_stores.chromadb_store import ChromaDBStore
from src.vector_stores.collection_manager import CollectionManager
from src.vector_stores.keyword_index import keyword_index
from src.vector_stores.metadata_filters import build_policy_scope_filter


class VectorSearchTool(BaseTool):
    name = "vector_search"
    description = "Semantic vector search over tenant-scoped policy chunks."

    def __init__(self, store=None, embedder=None) -> None:
        self.store = store or ChromaDBStore()
        self.embedder = embedder or EmbeddingFactory.create()
        self.collections = CollectionManager()

    def run(self, tenant_id: str = "", query: str = "", policy_id: str | None = None, top_k: int = 8, **kwargs: Any) -> dict[str, Any]:
        col = self.collections.collection_for_tenant(tenant_id)
        qv = self.embedder.embed_query(query)
        filters = build_policy_scope_filter(tenant_id, policy_id=policy_id)
        hits = self.store.query(col, qv, top_k=top_k, filters=filters)
        return {"results": [{"id": h.id, "content": h.content, "score": h.score, "metadata": h.metadata} for h in hits]}


class KeywordSearchTool(BaseTool):
    name = "keyword_search"
    description = "BM25 keyword search over tenant-scoped policy chunks."

    def __init__(self) -> None:
        self.collections = CollectionManager()

    def run(self, tenant_id: str = "", query: str = "", policy_id: str | None = None, top_k: int = 8, **kwargs: Any) -> dict[str, Any]:
        col = self.collections.collection_for_tenant(tenant_id)
        filters = build_policy_scope_filter(tenant_id, policy_id=policy_id)
        hits = keyword_index.search(col, query, top_k=top_k, filters=filters)
        return {"results": [{"id": h.id, "content": h.content, "score": h.score, "metadata": h.metadata} for h in hits]}
