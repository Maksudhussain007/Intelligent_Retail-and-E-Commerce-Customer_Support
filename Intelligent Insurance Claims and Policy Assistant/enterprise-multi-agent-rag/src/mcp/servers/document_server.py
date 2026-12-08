"""MCP Document, Retrieval, Database, Knowledge Graph, and Evaluation servers."""

from typing import Any

from src.tools.vector_search_tool import KeywordSearchTool, VectorSearchTool


class DocumentMCPServer:
    name = "document-server"

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": "list_documents", "description": "List tenant-scoped policy documents."}]

    def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        return {"tool": name, "status": "ok", "arguments": arguments}


class RetrievalMCPServer:
    name = "retrieval-server"

    def __init__(self) -> None:
        self.vector = VectorSearchTool()
        self.keyword = KeywordSearchTool()

    def list_tools(self) -> list[dict[str, str]]:
        return [
            {"name": "vector_search", "description": self.vector.description},
            {"name": "keyword_search", "description": self.keyword.description},
        ]

    def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        if name == "vector_search":
            return self.vector.run(**arguments)
        if name == "keyword_search":
            return self.keyword.run(**arguments)
        raise KeyError(f"Unknown retrieval tool '{name}'")


class DatabaseMCPServer:
    name = "database-server"

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": "sql_query", "description": "Execute read-only SQL analytics query."}]


class KnowledgeGraphMCPServer:
    name = "knowledge-graph-server"

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": "policy_relations", "description": "Fetch policy-endorsement-exclusion graph."}]


class EvaluationMCPServer:
    name = "evaluation-server"

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": "run_evaluation", "description": "Run RAG and insurance evaluation suite."}]
