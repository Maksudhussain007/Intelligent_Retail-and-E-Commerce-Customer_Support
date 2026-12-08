"""Chunker factory registering all chunking strategies including ClauseChunker."""

from src.chunking.agentic_chunker import AgenticChunker
from src.chunking.base_chunker import BaseChunker
from src.chunking.clause_chunker import ClauseChunker
from src.chunking.fixed_size_chunker import FixedSizeChunker
from src.chunking.hierarchical_chunker import HierarchicalChunker
from src.chunking.markdown_chunker import MarkdownChunker
from src.chunking.recursive_chunker import RecursiveChunker
from src.chunking.semantic_chunker import SemanticChunker
from src.chunking.sentence_chunker import SentenceChunker
from src.chunking.token_chunker import TokenChunker


class ChunkerFactory:
    _REGISTRY: dict[str, type[BaseChunker]] = {
        "clause": ClauseChunker,
        "fixed": FixedSizeChunker,
        "recursive": RecursiveChunker,
        "semantic": SemanticChunker,
        "token": TokenChunker,
        "sentence": SentenceChunker,
        "hierarchical": HierarchicalChunker,
        "markdown": MarkdownChunker,
        "agentic": AgenticChunker,
    }

    @classmethod
    def create(cls, strategy: str = "clause") -> BaseChunker:
        chunker_cls = cls._REGISTRY.get(strategy.lower(), ClauseChunker)
        return chunker_cls()
