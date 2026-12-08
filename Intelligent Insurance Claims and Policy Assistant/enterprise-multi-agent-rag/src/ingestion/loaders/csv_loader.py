"""CSV loader."""

import csv
from pathlib import Path

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class CSVLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"CSV file not found: {path}")
        try:
            lines: list[str] = []
            with path.open("r", encoding="utf-8", errors="replace", newline="") as fh:
                reader = csv.reader(fh)
                headers = next(reader, None)
                if headers:
                    lines.append(" | ".join(headers))
                for row in reader:
                    lines.append(" | ".join(row))
            text = "\n".join(lines)
            return LoadedDocument(
                content=text,
                pages=[{"page_number": 1, "text": text}],
                metadata={"source": str(path), "filename": path.name, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to read CSV '{path.name}': {exc}") from exc
