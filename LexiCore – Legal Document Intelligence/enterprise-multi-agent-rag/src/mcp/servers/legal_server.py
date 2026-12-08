"""MCP server exposing a narrow legal-tool catalogue when the MCP SDK is installed."""
from src.domain.legal.deadline_calculator import add_days
from src.domain.legal.contract_diff import compare_texts
from src.domain.legal.clause_classifier import classify_clause

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:  # Importing the application does not require optional MCP runtime.
    FastMCP = None

mcp = FastMCP("LexiCore Legal Tools") if FastMCP else None
if mcp:
    @mcp.tool()
    def classify_contract_clause(text: str) -> list[str]:
        """Return candidate clause categories; human review is required."""
        return classify_clause(text)
    @mcp.tool()
    def compare_contract_versions(previous_text: str, current_text: str) -> list[str]:
        """Return line-based differences between two supplied contract versions."""
        return compare_texts(previous_text, current_text)
    @mcp.tool()
    def calculate_contract_deadline(start_date: str, days: int) -> str:
        """Add calendar days to an ISO date; no holiday calendar is assumed."""
        from datetime import date
        return add_days(date.fromisoformat(start_date), days).isoformat()

def run():
    if mcp is None: raise RuntimeError("Install the optional MCP dependency to start this server")
    mcp.run()
