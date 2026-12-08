"""End-to-end RAG pipeline with input/output guardrails and LangGraph execution."""

from typing import Any

from src.guardrails.guardrail_manager import guardrail_manager
from src.orchestration.langgraph.graph_executor import GraphExecutor


class EndToEndRAGPipeline:
    def __init__(self, store=None, embedder=None, llm=None) -> None:
        self.executor = GraphExecutor(store=store, embedder=embedder, llm=llm)

    def run(
        self,
        tenant_id: str,
        user_id: str,
        role: str,
        query: str,
        policy_id: str | None = None,
        allowed_policy_ids: list[str] | None = None,
        conversation_summary: str = "",
        claimed_amount: float | None = None,
    ) -> dict[str, Any]:
        guard = guardrail_manager.validate_input(query)
        if not guard.allowed:
            return {
                "answer": guardrail_manager.sanitize_output(guard.blocked_reason or "Request blocked."),
                "citations": [],
                "confidence_score": 1.0,
                "abstained": True,
                "escalation_flag": False,
                "blocked_by_guardrail": True,
                "execution_trace": [],
            }

        state = self.executor.run(
            {
                "tenant_id": tenant_id,
                "user_id": user_id,
                "role": role,
                "policy_id": policy_id,
                "allowed_policy_ids": allowed_policy_ids,
                "conversation_summary": conversation_summary,
                "query": guard.sanitized_text,
                "claimed_amount": claimed_amount,
            }
        )
        safe_answer = guardrail_manager.sanitize_output(state.get("draft_answer", ""))
        return {
            "answer": safe_answer,
            "citations": state.get("citations", []),
            "confidence_score": state.get("confidence_score", 0.0),
            "abstained": state.get("abstained", False),
            "escalation_flag": state.get("escalation_flag", False),
            "escalation_reason": state.get("escalation_reason"),
            "intent": state.get("intent"),
            "execution_trace": state.get("execution_trace", []),
            "blocked_by_guardrail": False,
        }
