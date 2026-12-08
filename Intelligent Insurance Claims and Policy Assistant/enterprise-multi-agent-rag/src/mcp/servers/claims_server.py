"""MCP Claims Server (Section 2B) exposing claims checklist, eligibility, and payout tools."""

from typing import Any

from src.tools.claim_checklist_tool import ClaimChecklistTool
from src.tools.eligibility_check_tool import EligibilityCheckTool
from src.tools.payout_calculator_tool import PayoutCalculatorTool


class ClaimsMCPServer:
    name = "claims-server"

    def __init__(self) -> None:
        self.tools = {
            "claim_checklist": ClaimChecklistTool(),
            "eligibility_check": EligibilityCheckTool(),
            "payout_calculator": PayoutCalculatorTool(),
        }

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": k, "description": v.description} for k, v in self.tools.items()]

    def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        tool = self.tools.get(name)
        if not tool:
            raise KeyError(f"Unknown MCP tool '{name}'")
        return tool.run(**arguments)
