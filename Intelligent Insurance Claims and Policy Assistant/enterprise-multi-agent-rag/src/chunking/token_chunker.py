"""Token-budget chunker."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk
from src.utils.token_utils import estimate_tokens


class TokenChunker(BaseChunker):
    def __init__(self, max_tokens: int = 300) -> None:
        self.max_tokens = max_tokens

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        words = text.split()
        chunks: list[TextChunk] = []
        current: list[str] = []
        for w in words:
            candidate = " ".join(current + [w])
            if estimate_tokens(candidate) <= self.max_tokens:
                current.append(w)
            else:
                if current:
                    chunks.append(
                        TextChunk(
                            content=" ".join(current),
                            chunk_index=len(chunks),
                            page_number=page_num,
                            metadata=base_meta,
                        )
                    )
                current = [w]
        if current:
            chunks.append(
                TextChunk(
                    content=" ".join(current),
                    chunk_index=len(chunks),
                    page_number=page_num,
                    metadata=base_meta,
                )
            )
        return chunks
