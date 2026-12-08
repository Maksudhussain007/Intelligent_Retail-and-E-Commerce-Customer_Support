"""MCP Client, MultiServerClient, ConnectionManager, and Resources."""

from typing import Any

from src.mcp.servers.claims_server import ClaimsMCPServer
from src.mcp.servers.document_server import DocumentMCPServer, RetrievalMCPServer


class MCPClient:
    def __init__(self, server: Any) -> None:
        self.server = server

    def list_tools(self) -> list[dict[str, str]]:
        return self.server.list_tools()

    def call(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        return self.server.call_tool(tool_name, arguments)


class MultiServerClient:
    def __init__(self) -> None:
        self.servers = {
            "claims": ClaimsMCPServer(),
            "documents": DocumentMCPServer(),
            "retrieval": RetrievalMCPServer(),
        }

    def call(self, server_name: str, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        srv = self.servers.get(server_name)
        if not srv:
            raise KeyError(f"Unknown MCP server '{server_name}'")
        return srv.call_tool(tool_name, arguments)


class ConnectionManager:
    def __init__(self) -> None:
        self.multi = MultiServerClient()


class DocumentResources:
    def uri_for(self, tenant_id: str, document_id: str) -> str:
        return f"insurance://{tenant_id}/documents/{document_id}"


class KnowledgeResources:
    def uri_for(self, tenant_id: str, policy_id: str) -> str:
        return f"insurance://{tenant_id}/policies/{policy_id}"
