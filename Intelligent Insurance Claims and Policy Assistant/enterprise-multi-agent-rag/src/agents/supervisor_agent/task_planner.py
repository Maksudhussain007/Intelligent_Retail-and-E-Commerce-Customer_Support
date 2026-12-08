"""Task planner, decomposer, router, delegation manager, and response aggregator."""

from src.core.constants import INSURANCE_DISCLAIMER, IntentType


class TaskDecomposer:
    def decompose(self, query: str, intent: IntentType) -> list[str]:
        if intent == IntentType.OUT_OF_SCOPE:
            return []
        if intent == IntentType.COVERAGE_ANALYSIS:
            return ["understand_query", "retrieve_coverage_and_exclusions", "rerank_with_endorsements", "generate_cited_analysis", "validate"]
        if intent == IntentType.CLAIM_ELIGIBILITY:
            return ["check_deterministic_eligibility", "retrieve_policy_clauses", "generate_cited_explanation", "validate"]
        if intent == IntentType.CLAIM_DOCUMENT_CHECK:
            return ["classify_claim_type", "evaluate_document_checklist", "report_missing_documents"]
        return ["understand_query", "retrieve_policy_clauses", "rerank_context", "generate_cited_answer", "validate"]


class TaskPlanner:
    def __init__(self) -> None:
        self.decomposer = TaskDecomposer()

    def plan(self, query: str, intent: IntentType) -> list[str]:
        return self.decomposer.decompose(query, intent)


class AgentRouter:
    def route(self, intent: IntentType) -> list[str]:
        if intent == IntentType.OUT_OF_SCOPE:
            return []
        return [
            "query_understanding_agent",
            "retrieval_agent",
            "reranking_agent",
            "answer_generation_agent",
            "validation_agent",
        ]


class DelegationManager:
    def delegate(self, agent_names: list[str], payload: dict) -> list[dict]:
        return [{"agent": name, "status": "scheduled", "tenant_id": payload.get("tenant_id")} for name in agent_names]


class ResponseAggregator:
    def aggregate(self, answer: str, citations: list[dict], confidence: float, escalated: bool) -> dict:
        final = answer.strip()
        if INSURANCE_DISCLAIMER not in final:
            final = f"{final}\n\n{INSURANCE_DISCLAIMER}"
        return {
            "answer": final,
            "citations": citations,
            "confidence_score": confidence,
            "escalated_to_human": escalated,
        }
