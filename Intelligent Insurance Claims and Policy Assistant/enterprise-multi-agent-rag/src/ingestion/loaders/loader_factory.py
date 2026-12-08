"""Loader factory mapping file extensions to document loaders."""

from pathlib import Path

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.csv_loader import CSVLoader
from src.ingestion.loaders.docx_loader import DOCXLoader
from src.ingestion.loaders.excel_loader import ExcelLoader
from src.ingestion.loaders.html_loader import HTMLLoader
from src.ingestion.loaders.image_loader import ImageLoader
from src.ingestion.loaders.json_loader import JSONLoader
from src.ingestion.loaders.pdf_loader import LoadedDocument, PDFLoader
from src.ingestion.loaders.text_loader import TextLoader


class LoaderFactory:
    _LOADERS = {
        ".pdf": PDFLoader,
        ".docx": DOCXLoader,
        ".txt": TextLoader,
        ".md": TextLoader,
        ".csv": CSVLoader,
        ".xlsx": ExcelLoader,
        ".json": JSONLoader,
        ".html": HTMLLoader,
        ".htm": HTMLLoader,
        ".png": ImageLoader,
        ".jpg": ImageLoader,
        ".jpeg": ImageLoader,
    }

    @classmethod
    def load(cls, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        ext = path.suffix.lower()
        loader_cls = cls._LOADERS.get(ext)
        if not loader_cls:
            raise DocumentIngestionError(f"Unsupported file extension: '{ext}'")
        return loader_cls().load(path)
