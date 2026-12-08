"""Document, metadata, citation, SQL, web, and knowledge graph tools."""

from typing import Any

from src.tools.base_tool import BaseTool


class DocumentSearchTool(BaseTool):
    name = "document_search"
    description = "Search document metadata in PostgreSQL within tenant scope."

    def run(self, db=None, tenant_id: str = "", policy_id: str | None = None, **kwargs: Any) -> dict[str, Any]:
        if db is None:
            return {"documents": []}
        from src.database.repositories.document_repository import DocumentRepository

        docs = DocumentRepository(db).list_by_tenant(tenant_id=tenant_id, policy_id=policy_id)
        return {"documents": [{"id": d.id, "filename": d.filename, "type": d.document_type} for d in docs]}


class CitationTool(BaseTool):
    name = "citation_formatter"
    description = "Format chunk metadata into standard [Document | Section | Clause | Page] citations."

    def run(self, chunks: list[dict[str, Any]] | None = None, **kwargs: Any) -> dict[str, Any]:
        citations = []
        for ch in chunks or []:
            meta = ch.get("metadata", ch)
            citations.append(
                {
                    "document_name": meta.get("document_name", "Policy Document"),
                    "section": meta.get("section", "General"),
                    "clause_number": meta.get("clause_number"),
                    "page_number": meta.get("page_number", 1),
                    "excerpt": (ch.get("content") or "")[:200],
                }
            )
        return {"citations": citations}
