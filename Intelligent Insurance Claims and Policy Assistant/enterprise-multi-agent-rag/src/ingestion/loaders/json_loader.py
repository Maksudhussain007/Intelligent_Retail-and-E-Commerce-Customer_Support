"""JSON loader."""

import json
from pathlib import Path

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class JSONLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"JSON file not found: {path}")
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            text = json.dumps(data, indent=2, ensure_ascii=False)
            return LoadedDocument(
                content=text,
                pages=[{"page_number": 1, "text": text}],
                metadata={"source": str(path), "filename": path.name, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to read JSON '{path.name}': {exc}") from exc
