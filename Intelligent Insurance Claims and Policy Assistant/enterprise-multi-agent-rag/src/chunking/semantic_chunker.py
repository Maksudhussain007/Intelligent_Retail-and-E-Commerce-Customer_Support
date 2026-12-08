"""Semantic chunker grouping sentences by lexical/embedding similarity."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk
from src.utils.text_utils import extract_sentences


class SemanticChunker(BaseChunker):
    def __init__(self, similarity_threshold: float = 0.15, max_chars: int = 1000) -> None:
        self.similarity_threshold = similarity_threshold
        self.max_chars = max_chars

    @staticmethod
    def _jaccard(a: str, b: str) -> float:
        sa = set(a.lower().split())
        sb = set(b.lower().split())
        if not sa or not sb:
            return 0.0
        return len(sa & sb) / len(sa | sb)

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        sentences = extract_sentences(text)
        if not sentences:
            return []
        chunks: list[TextChunk] = []
        current = sentences[0]
        for sent in sentences[1:]:
            sim = self._jaccard(current, sent)
            if sim >= self.similarity_threshold and len(current) + len(sent) + 1 <= self.max_chars:
                current = f"{current} {sent}"
            else:
                chunks.append(
                    TextChunk(content=current, chunk_index=len(chunks), page_number=page_num, metadata=base_meta)
                )
                current = sent
        chunks.append(TextChunk(content=current, chunk_index=len(chunks), page_number=page_num, metadata=base_meta))
        return chunks
