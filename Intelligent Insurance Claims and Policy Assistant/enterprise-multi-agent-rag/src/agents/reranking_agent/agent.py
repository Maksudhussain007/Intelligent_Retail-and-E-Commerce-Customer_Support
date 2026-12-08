"""Agent 06: Reranking Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.reranking_agent.cross_encoder_reranker import (
    ContextBuilder,
    ContextDeduplicator,
    ContextFilter,
    CrossEncoderReranker,
)
from src.agents.reranking_agent.precedence_resolver import PrecedenceResolver
from src.agents.reranking_agent.schemas import RerankingAgentOutput


class RerankingAgent(BaseAgent):
    name = "reranking_agent"

    def __init__(self) -> None:
        self.reranker = CrossEncoderReranker()
        self.dedup = ContextDeduplicator()
        self.filter = ContextFilter()
        self.precedence = PrecedenceResolver()
        self.builder = ContextBuilder()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = str(payload.get("rewritten_query") or payload.get("query", ""))
        chunks = list(payload.get("chunks", []))
        top_n = int(payload.get("top_n", 6))

        deduped = self.dedup.deduplicate(chunks)
        reranked = self.reranker.rerank(query, deduped)
        filtered = self.filter.filter_by_score(reranked, min_score=0.18)
        resolved, endorsements_present = self.precedence.apply_precedence(filtered)
        top_chunks = resolved[:top_n]
        context = self.builder.build(top_chunks)

        return RerankingAgentOutput(
            reranked_chunks=top_chunks,
            compressed_context=context,
            endorsements_present=endorsements_present,
        ).model_dump()
