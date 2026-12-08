"""Database connector for external SQL policy/claim feeds."""

from sqlalchemy import create_engine, text


class DatabaseConnector:
    def __init__(self, connection_url: str) -> None:
        self.engine = create_engine(connection_url, pool_pre_ping=True)

    def fetch_rows(self, query: str, params: dict | None = None) -> list[dict]:
        with self.engine.connect() as conn:
            result = conn.execute(text(query), params or {}).mappings().all()
            return [dict(r) for r in result]
