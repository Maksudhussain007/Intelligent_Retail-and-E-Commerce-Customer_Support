"""PDF loader using pypdf with per-page text extraction."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pypdf import PdfReader

from src.core.exceptions import DocumentIngestionError


@dataclass
class LoadedDocument:
    content: str
    pages: list[dict[str, Any]] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


class PDFLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"PDF file not found: {path}")
        try:
            reader = PdfReader(str(path))
            pages: list[dict[str, Any]] = []
            parts: list[str] = []
            for idx, page in enumerate(reader.pages, start=1):
                txt = (page.extract_text() or "").strip()
                pages.append({"page_number": idx, "text": txt})
                if txt:
                    parts.append(txt)
            full_text = "\n\n".join(parts)
            return LoadedDocument(
                content=full_text,
                pages=pages,
                metadata={
                    "source": str(path),
                    "filename": path.name,
                    "page_count": len(reader.pages),
                    "is_scanned": len(full_text.strip()) == 0,
                },
            )
        except DocumentIngestionError:
            raise
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to parse PDF '{path.name}': {exc}") from exc
