"""Web URL loader using httpx and BeautifulSoup."""

import httpx
from bs4 import BeautifulSoup

from src.core.exceptions import DocumentIngestionError
from src.ingestion.loaders.pdf_loader import LoadedDocument


class WebLoader:
    def load(self, url: str, timeout: float = 15.0) -> LoadedDocument:
        try:
            resp = httpx.get(url, timeout=timeout, follow_redirects=True)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "html.parser")
            for tag in soup(["script", "style"]):
                tag.decompose()
            text = soup.get_text(separator="\n", strip=True)
            return LoadedDocument(
                content=text,
                pages=[{"page_number": 1, "text": text}],
                metadata={"source": url, "filename": url, "page_count": 1},
            )
        except Exception as exc:
            raise DocumentIngestionError(f"Failed to fetch URL '{url}': {exc}") from exc
