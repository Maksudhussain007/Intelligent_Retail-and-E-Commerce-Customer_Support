"""Recursive character chunker splitting on paragraphs, sentences, then words."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk


class RecursiveChunker(BaseChunker):
    def __init__(self, chunk_size: int = 800, chunk_overlap: int = 120) -> None:
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def _split_recursive(self, text: str, separators: list[str]) -> list[str]:
        if len(text) <= self.chunk_size or not separators:
            return [text] if text.strip() else []
        sep = separators[0]
        parts = text.split(sep) if sep else list(text)
        result: list[str] = []
        current = ""
        for part in parts:
            candidate = f"{current}{sep}{part}".strip() if current else part.strip()
            if len(candidate) <= self.chunk_size:
                current = candidate
            else:
                if current:
                    result.append(current)
                if len(part) > self.chunk_size:
                    result.extend(self._split_recursive(part, separators[1:]))
                    current = ""
                else:
                    current = part.strip()
        if current:
            result.append(current)
        return result

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        pieces = self._split_recursive(text, ["\n\n", "\n", ". ", " "])
        return [
            TextChunk(content=p, chunk_index=i, page_number=page_num, metadata=base_meta)
            for i, p in enumerate(pieces)
        ]
