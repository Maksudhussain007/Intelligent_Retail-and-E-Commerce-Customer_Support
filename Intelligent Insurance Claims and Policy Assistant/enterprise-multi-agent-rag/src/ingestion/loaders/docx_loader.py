"""DOCX loader using python-docx."""

from pathlib import Path

from docx import Document as DocxDocument

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class DOCXLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"DOCX file not found: {path}")
        try:
            doc = DocxDocument(str(path))
            paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
            for table in doc.tables:
                for row in table.rows:
                    cells = [c.text.strip() for c in row.cells if c.text.strip()]
                    if cells:
                        paragraphs.append(" | ".join(cells))
            full_text = "\n".join(paragraphs)
            return LoadedDocument(
                content=full_text,
                pages=[{"page_number": 1, "text": full_text}],
                metadata={"source": str(path), "filename": path.name, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to parse DOCX '{path.name}': {exc}") from exc
