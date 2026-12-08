"""Agent 05: Retrieval Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.retrieval_agent.coverage_exclusion_retriever import CoverageExclusionRetriever
from src.agents.retrieval_agent.schemas import RetrievalAgentOutput
from src.agents.retrieval_agent.semantic_retriever import HybridRetriever
from src.vector_stores.metadata_filters import build_policy_scope_filter


class RetrievalAgent(BaseAgent):
    name = "retrieval_agent"

    def __init__(self, store=None, embedder=None) -> None:
        self.hybrid = HybridRetriever(store=store, embedder=embedder)
        self.paired = CoverageExclusionRetriever(self.hybrid)

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        tenant_id = str(payload["tenant_id"])
        query = str(payload.get("rewritten_query") or payload.get("query", ""))
        policy_id = payload.get("policy_id")
        allowed_policy_ids = payload.get("allowed_policy_ids")
        top_k = int(payload.get("top_k", 10))
        paired_mode = bool(payload.get("needs_coverage_and_exclusions", True))

        if paired_mode:
            hits = self.paired.retrieve_paired(
                tenant_id=tenant_id,
                query=query,
                policy_id=policy_id,
                allowed_policy_ids=allowed_policy_ids,
                top_k=top_k,
            )
            strategy = "paired_coverage_exclusion_hybrid"
        else:
            filters = build_policy_scope_filter(
                tenant_id=tenant_id,
                policy_id=policy_id,
                allowed_policy_ids=allowed_policy_ids,
            )
            hits = self.hybrid.retrieve(tenant_id, query, top_k=top_k, filters=filters)
            strategy = "hybrid"

        chunks = [
            {
                "id": h.id,
                "content": h.content,
                "score": round(h.score, 4),
                "chunk_role": h.metadata.get("chunk_role", "general"),
                "section": h.metadata.get("section", "General"),
                "clause_number": h.metadata.get("clause_number"),
                "page_number": h.metadata.get("page_number", 1),
                "document_name": h.metadata.get("document_name", "Policy Document"),
                "document_type": h.metadata.get("document_type", "policy_wording"),
                "policy_id": h.metadata.get("policy_id"),
                "metadata": h.metadata,
            }
            for h in hits
        ]
        return RetrievalAgentOutput(
            strategy_used=strategy,
            chunks=chunks,
            total_retrieved=len(chunks),
        ).model_dump()
