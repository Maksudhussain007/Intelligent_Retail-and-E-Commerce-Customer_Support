"""HTML loader using BeautifulSoup."""

from pathlib import Path
from bs4 import BeautifulSoup

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class HTMLLoader:
    def load(self, file_path: str | Path) -> LoadedDocument:
        path = Path(file_path)
        if not path.exists():
            raise DocumentIngestionError(f"HTML file not found: {path}")
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
            soup = BeautifulSoup(raw, "html.parser")
            for tag in soup(["script", "style"]):
                tag.decompose()
            text = soup.get_text(separator="\n", strip=True)
            return LoadedDocument(
                content=text,
                pages=[{"page_number": 1, "text": text}],
                metadata={"source": str(path), "filename": path.name, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to parse HTML '{path.name}': {exc}") from exc
