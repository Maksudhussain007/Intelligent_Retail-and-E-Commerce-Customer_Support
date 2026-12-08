"""Structure-aware insurance policy clause chunker (Section 2B)."""

from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk
from src.ingestion.parsers.clause_structure_parser import ClauseStructureParser
from src.utils.token_utils import estimate_tokens


class ClauseChunker(BaseChunker):
    """Keeps section, clause, definition, and exclusion boundaries intact."""

    def __init__(self, max_chunk_size: int = 1600) -> None:
        self.max_chunk_size = max_chunk_size
        self.parser = ClauseStructureParser()

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        parsed = self.parser.parse(text, page_number=page_num)

        chunks: list[TextChunk] = []
        idx = 0
        for clause in parsed:
            if len(clause.text) <= self.max_chunk_size:
                chunks.append(
                    TextChunk(
                        content=clause.text,
                        chunk_index=idx,
                        section=clause.section,
                        clause_number=clause.clause_number,
                        heading_path=clause.heading_path,
                        page_number=clause.page_number,
                        chunk_role=clause.chunk_role,
                        token_count=estimate_tokens(clause.text),
                        metadata={**base_meta, "heading_path": clause.heading_path},
                    )
                )
                idx += 1
            else:
                # Split oversized clause on sentence/paragraph boundaries while preserving metadata
                paragraphs = [p.strip() for p in clause.text.split("\n") if p.strip()]
                current = ""
                for para in paragraphs:
                    if len(current) + len(para) + 1 <= self.max_chunk_size:
                        current = f"{current}\n{para}".strip()
                    else:
                        if current:
                            chunks.append(
                                TextChunk(
                                    content=current,
                                    chunk_index=idx,
                                    section=clause.section,
                                    clause_number=clause.clause_number,
                                    heading_path=clause.heading_path,
                                    page_number=clause.page_number,
                                    chunk_role=clause.chunk_role,
                                    metadata={**base_meta, "heading_path": clause.heading_path},
                                )
                            )
                            idx += 1
                        current = para
                if current:
                    chunks.append(
                        TextChunk(
                            content=current,
                            chunk_index=idx,
                            section=clause.section,
                            clause_number=clause.clause_number,
                            heading_path=clause.heading_path,
                            page_number=clause.page_number,
                            chunk_role=clause.chunk_role,
                            metadata={**base_meta, "heading_path": clause.heading_path},
                        )
                    )
                    idx += 1
        return chunks
