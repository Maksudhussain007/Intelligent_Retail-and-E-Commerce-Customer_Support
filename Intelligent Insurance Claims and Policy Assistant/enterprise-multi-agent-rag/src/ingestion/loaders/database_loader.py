"""Database row loader for SQL-backed policy records."""

from sqlalchemy import text
from sqlalchemy.orm import Session

from src.ingestion.loaders.pdf_loader import LoadedDocument


class DatabaseLoader:
    def load_query(self, db: Session, sql: str, params: dict | None = None) -> LoadedDocument:
        rows = db.execute(text(sql), params or {}).mappings().all()
        lines = [" | ".join(f"{k}: {v}" for k, v in row.items()) for row in rows]
        content = "\n".join(lines)
        return LoadedDocument(
            content=content,
            pages=[{"page_number": 1, "text": content}],
            metadata={"source": "database", "row_count": len(rows), "page_count": 1},
        )
