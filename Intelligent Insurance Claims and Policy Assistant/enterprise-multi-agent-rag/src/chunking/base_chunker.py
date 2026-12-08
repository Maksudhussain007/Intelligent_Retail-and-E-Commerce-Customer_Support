"""Base chunker interface and TextChunk data structure."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from src.core.constants import ChunkRole
from src.utils.token_utils import estimate_tokens


@dataclass
class TextChunk:
    content: str
    chunk_index: int
    section: str = "General"
    clause_number: str | None = None
    heading_path: str | None = None
    page_number: int = 1
    chunk_role: str = ChunkRole.GENERAL.value
    token_count: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.token_count == 0 and self.content:
            self.token_count = estimate_tokens(self.content)


class BaseChunker(ABC):
    @abstractmethod
    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        raise NotImplementedError
