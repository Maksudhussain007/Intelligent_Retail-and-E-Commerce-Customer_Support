"""Vector stores package exports."""

from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument, VectorSearchResult
from src.vector_stores.chromadb_store import ChromaDBStore
from src.vector_stores.collection_manager import CollectionManager
from src.vector_stores.index_operations import IndexOperations
from src.vector_stores.keyword_index import KeywordIndex, keyword_index
from src.vector_stores.metadata_filters import build_policy_scope_filter
from src.vector_stores.vector_store_factory import VectorStoreFactory

__all__ = [
    "BaseVectorStore",
    "ChromaDBStore",
    "CollectionManager",
    "IndexOperations",
    "KeywordIndex",
    "VectorDocument",
    "VectorSearchResult",
    "VectorStoreFactory",
    "build_policy_scope_filter",
    "keyword_index",
]
