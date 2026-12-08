"""Vector store factory selecting ChromaDB by default."""

from src.vector_stores.azure_ai_search import AzureAISearchStore
from src.vector_stores.base_vector_store import BaseVectorStore
from src.vector_stores.chromadb_store import ChromaDBStore
from src.vector_stores.faiss_store import FAISSStore
from src.vector_stores.pgvector_store import PgVectorStore
from src.vector_stores.pinecone_store import PineconeStore
from src.vector_stores.qdrant_store import QdrantStore


class VectorStoreFactory:
    @classmethod
    def create(cls, provider: str = "chromadb", **kwargs) -> BaseVectorStore:
        p = provider.lower()
        if p == "pinecone":
            return PineconeStore(**kwargs)
        if p == "faiss":
            return FAISSStore()
        if p == "qdrant":
            return QdrantStore(**kwargs)
        if p == "pgvector":
            return PgVectorStore(**kwargs)
        if p == "azure_ai_search":
            return AzureAISearchStore(**kwargs)
        return ChromaDBStore(**kwargs)
