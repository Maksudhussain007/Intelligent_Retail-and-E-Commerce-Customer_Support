"""Agentic chunker that delegates to ClauseChunker for legal/insurance structure."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk
from src.chunking.clause_chunker import ClauseChunker


class AgenticChunker(BaseChunker):
    def __init__(self) -> None:
        self._clause_chunker = ClauseChunker()

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        return self._clause_chunker.chunk(text, metadata)
