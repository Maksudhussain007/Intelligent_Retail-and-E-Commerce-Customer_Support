"""Plain text and Markdown loader."""

from pathlib import Path

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class TextLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"Text file not found: {path}")
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
            return LoadedDocument(
                content=text,
                pages=[{"page_number": 1, "text": text}],
                metadata={"source": str(path), "filename": path.name, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to read text file '{path.name}': {exc}") from exc
