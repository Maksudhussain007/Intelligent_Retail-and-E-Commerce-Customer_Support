"""Document ingestion pipeline running DocumentIngestionAgent + Guardrail document injection scan."""

from typing import Any

from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
from src.guardrails.guardrail_manager import guardrail_manager


class DocumentIngestionPipeline:
    def __init__(self) -> None:
        self.agent = DocumentIngestionAgent()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        res = self.agent.execute(payload)
        if not res.success:
            return {"success": False, "error": res.error}
        out = res.output
        doc_guard = guardrail_manager.validate_document_text(out.get("cleaned_text", ""))
        if not doc_guard.allowed:
            out["injection_detected"] = True
            out["is_valid"] = False
            out["validation_errors"] = out.get("validation_errors", []) + [doc_guard.blocked_reason]
        return {"success": True, **out}
