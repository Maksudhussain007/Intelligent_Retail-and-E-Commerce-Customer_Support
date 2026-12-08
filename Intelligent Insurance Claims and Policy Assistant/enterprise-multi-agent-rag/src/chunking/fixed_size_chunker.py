"""Fixed-size character chunker with overlap."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk


class FixedSizeChunker(BaseChunker):
    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 120) -> None:
        self.chunk_size = chunk_size
        self.chunk_overlap = min(chunk_overlap, chunk_size // 2)

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        chunks: list[TextChunk] = []
        start = 0
        idx = 0
        while start < len(text):
            end = min(len(text), start + self.chunk_size)
            piece = text[start:end].strip()
            if piece:
                chunks.append(
                    TextChunk(
                        content=piece,
                        chunk_index=idx,
                        page_number=page_num,
                        metadata=base_meta,
                    )
                )
                idx += 1
            if end == len(text):
                break
            start = end - self.chunk_overlap
        return chunks
