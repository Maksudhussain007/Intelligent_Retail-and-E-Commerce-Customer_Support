"""Chunking strategy selector, quality checker, embedding generator, metadata enricher, and index manager."""

from typing import Any

from src.chunking.base_chunker import TextChunk
from src.chunking.chunker_factory import ChunkerFactory
from src.core.constants import DocumentType
from src.embeddings.base_embedding import BaseEmbedding
from src.embeddings.embedding_factory import EmbeddingFactory
from src.vector_stores.base_vector_store import BaseVectorStore, VectorDocument
from src.vector_stores.chromadb_store import ChromaDBStore
from src.vector_stores.collection_manager import CollectionManager
from src.vector_stores.index_operations import IndexOperations


class ChunkingStrategySelector:
    def select(self, document_type: str) -> str:
        if document_type in (
            DocumentType.POLICY_WORDING.value,
            DocumentType.ENDORSEMENT.value,
            DocumentType.RIDER.value,
        ):
            return "clause"
        if document_type == DocumentType.POLICY_SCHEDULE.value:
            return "hierarchical"
        return "recursive"


class ChunkQualityChecker:
    def filter_valid(self, chunks: list[TextChunk], min_chars: int = 15) -> list[TextChunk]:
        return [c for c in chunks if len(c.content.strip()) >= min_chars]


class EmbeddingGenerator:
    def __init__(self, embedder: BaseEmbedding | None = None) -> None:
        self.embedder = embedder or EmbeddingFactory.create()

    def generate(self, chunks: list[TextChunk]) -> list[list[float]]:
        return self.embedder.embed_documents([c.content for c in chunks])


class MetadataEnricher:
    def enrich(self, chunks: list[TextChunk], base_metadata: dict[str, Any]) -> list[TextChunk]:
        for c in chunks:
            c.metadata = {
                **base_metadata,
                **c.metadata,
                "section": c.section,
                "clause_number": c.clause_number or "",
                "heading_path": c.heading_path or "",
                "page_number": c.page_number,
                "chunk_role": c.chunk_role,
                "chunk_index": c.chunk_index,
            }
        return chunks


class VectorIndexManager:
    def __init__(self, store: BaseVectorStore | None = None) -> None:
        self.store = store or ChromaDBStore()
        self.ops = IndexOperations(self.store)
        self.collections = CollectionManager()

    def index(
        self,
        tenant_id: str,
        document_id: str,
        chunks: list[TextChunk],
        embeddings: list[list[float]],
    ) -> tuple[str, list[str]]:
        col_name = self.collections.collection_for_tenant(tenant_id)
        docs = [
            VectorDocument(
                id=f"{document_id}_c{c.chunk_index}",
                content=c.content,
                embedding=vec,
                metadata=c.metadata,
            )
            for c, vec in zip(chunks, embeddings)
        ]
        ids = self.ops.index_documents(col_name, docs)
        return col_name, ids


class IncrementalIndexer:
    def __init__(self, manager: VectorIndexManager) -> None:
        self.manager = manager


class IndexValidator:
    def validate(self, store: BaseVectorStore, collection_name: str, expected_min: int) -> bool:
        return store.count(collection_name) >= expected_min
