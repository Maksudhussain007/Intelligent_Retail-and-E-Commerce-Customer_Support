"""Markdown header-aware chunker."""

import re
from typing import Any

from src.chunking.base_chunker import BaseChunker, TextChunk


class MarkdownChunker(BaseChunker):
    HEADER_RE = re.compile(r"^(#{1,6})\s+(.+)$")

    def chunk(self, text: str, metadata: dict[str, Any] | None = None) -> list[TextChunk]:
        base_meta = dict(metadata or {})
        page_num = int(base_meta.get("page_number", 1))
        chunks: list[TextChunk] = []
        heading = "Document"
        buf: list[str] = []
        for line in text.splitlines():
            m = self.HEADER_RE.match(line.strip())
            if m:
                if buf:
                    chunks.append(
                        TextChunk(
                            content="\n".join(buf).strip(),
                            chunk_index=len(chunks),
                            section=heading,
                            heading_path=heading,
                            page_number=page_num,
                            metadata=base_meta,
                        )
                    )
                    buf.clear()
                heading = m.group(2).strip()
            else:
                buf.append(line)
        if buf:
            content = "\n".join(buf).strip()
            if content:
                chunks.append(
                    TextChunk(
                        content=content,
                        chunk_index=len(chunks),
                        section=heading,
                        heading_path=heading,
                        page_number=page_num,
                        metadata=base_meta,
                    )
                )
        return chunks
