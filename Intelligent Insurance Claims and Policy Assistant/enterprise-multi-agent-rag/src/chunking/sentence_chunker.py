"""Sentence-based chunker."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk
from src.utils.text_utils import extract_sentences


class SentenceChunker(BaseChunker):
    def __init__(self, max_sentences: int = 6) -> None:
        self.max_sentences = max_sentences

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        sentences = extract_sentences(text)
        chunks: list[TextChunk] = []
        for i in range(0, len(sentences), self.max_sentences):
            group = " ".join(sentences[i : i + self.max_sentences]).strip()
            if group:
                chunks.append(
                    TextChunk(
                        content=group,
                        chunk_index=len(chunks),
                        page_number=page_num,
                        metadata=base_meta,
                    )
                )
        return chunks
