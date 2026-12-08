"""Remaining tool modules (metadata, sql, web, knowledge graph, and aliases)."""

from typing import Any
from sqlalchemy import text

from src.tools.base_tool import BaseTool


class MetadataSearchTool(BaseTool):
    name = "metadata_search"
    description = "Filter policy chunks by chunk_role or document_type."

    def run(self, chunks: list[dict[str, Any]] | None = None, chunk_role: str | None = None, **kwargs: Any) -> dict[str, Any]:
        res = [c for c in (chunks or []) if not chunk_role or c.get("chunk_role") == chunk_role]
        return {"results": res}


class SQLQueryTool(BaseTool):
    name = "sql_query"
    description = "Execute read-only parameterized SQL queries."
    required_permission = "analytics:view"

    def run(self, db=None, sql: str = "", params: dict | None = None, **kwargs: Any) -> dict[str, Any]:
        if db is None or not sql.strip().lower().startswith("select"):
            return {"rows": [], "error": "Only read-only SELECT queries are permitted."}
        rows = db.execute(text(sql), params or {}).mappings().all()
        return {"rows": [dict(r) for r in rows]}
