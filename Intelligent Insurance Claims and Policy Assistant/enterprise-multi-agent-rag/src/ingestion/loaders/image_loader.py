"""Image loader (delegates OCR when configured)."""

from pathlib import Path

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument
from src.ingestion.parsers.ocr_parser import OCRParser


class ImageLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"Image file not found: {path}")
        ocr = OCRParser()
        text = ocr.extract_text(path)
        return LoadedDocument(
            content=text,
            pages=[{"page_number": 1, "text": text}],
            metadata={
                "source": str(path),
                "filename": path.name,
                "page_count": 1,
                "is_scanned": len(text.strip()) == 0,
            },
        )
