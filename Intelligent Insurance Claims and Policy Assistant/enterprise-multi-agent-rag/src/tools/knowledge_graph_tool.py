"""Web search and knowledge graph tools."""

from typing import Any

from src.tools.base_tool import BaseTool


class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Disabled by default for closed-book insurance policy grounding."

    def run(self, query: str = "", **kwargs: Any) -> dict[str, Any]:
        return {"results": [], "note": "Closed-book policy RAG restricts answers to uploaded policy documents."}


class KnowledgeGraphTool(BaseTool):
    name = "knowledge_graph"
    description = "Query policy-endorsement-exclusion relationships."

    def run(self, policy_id: str = "", **kwargs: Any) -> dict[str, Any]:
        return {"policy_id": policy_id, "relations": []}
