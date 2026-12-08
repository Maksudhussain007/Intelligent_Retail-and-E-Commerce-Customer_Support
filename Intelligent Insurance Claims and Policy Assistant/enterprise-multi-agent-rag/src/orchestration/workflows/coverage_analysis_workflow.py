"""Coverage analysis workflow combining Retrieval + Reranking + CoverageAnalyzer."""

from typing import Any

from src.agents.reranking_agent.agent import RerankingAgent
from src.agents.retrieval_agent.agent import RetrievalAgent
from src.domain.insurance.coverage_analyzer import CoverageAnalyzer


class CoverageAnalysisWorkflow:
    def __init__(self, store=None, embedder=None) -> None:
        self.retriever = RetrievalAgent(store=store, embedder=embedder)
        self.reranker = RerankingAgent()
        self.analyzer = CoverageAnalyzer()

    def run(
        self,
        tenant_id: str,
        policy_id: str | None,
        incident_description: str,
        allowed_policy_ids: list[str] | None = None,
    ) -> dict[str, Any]:
        ret = self.retriever.execute(
            {
                "tenant_id": tenant_id,
                "query": incident_description,
                "policy_id": policy_id,
                "allowed_policy_ids": allowed_policy_ids,
                "needs_coverage_and_exclusions": True,
                "top_k": 12,
            }
        ).output
        reranked = self.reranker.execute(
            {
                "query": incident_description,
                "chunks": ret.get("chunks", []),
                "top_n": 8,
            }
        ).output
        result = self.analyzer.analyze(
            incident_description=incident_description,
            retrieved_chunks=reranked.get("reranked_chunks", []),
        )
        return result.model_dump()
