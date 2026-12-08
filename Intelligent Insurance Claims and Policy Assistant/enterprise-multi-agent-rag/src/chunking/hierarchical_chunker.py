"""Hierarchical parent-child chunker."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk
from src.chunking.clause_chunker import ClauseChunker
from src.chunking.recursive_chunker import RecursiveChunker


class HierarchicalChunker(BaseChunker):
    def __init__(self) -> None:
        self.parent_chunker = ClauseChunker(max_chunk_size=1800)
        self.child_chunker = RecursiveChunker(chunk_size=600, chunk_overlap=80)

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        parents = self.parent_chunker.chunk(text, metadata)
        all_chunks: list[TextChunk] = []
        for p_idx, parent in enumerate(parents):
            children = self.child_chunker.chunk(parent.content, metadata)
            for child in children:
                child.chunk_index = len(all_chunks)
                child.section = parent.section
                child.clause_number = parent.clause_number
                child.heading_path = parent.heading_path
                child.chunk_role = parent.chunk_role
                child.metadata["parent_index"] = p_idx
                child.metadata["parent_content"] = parent.content
                all_chunks.append(child)
        return all_chunks
