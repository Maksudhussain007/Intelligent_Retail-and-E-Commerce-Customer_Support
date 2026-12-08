"""Paired retrieval of coverage + exclusions + conditions + endorsements (Section 2B)."""

from typing import Any

from src.agents.retrieval_agent.semantic_retriever import HybridRetriever
from src.vector_stores.base_vector_store import VectorSearchResult
from src.vector_stores.metadata_filters import build_policy_scope_filter


class CoverageExclusionRetriever:
    def __init__(self, hybrid: HybridRetriever) -> None:
        self.hybrid = hybrid

    def retrieve_paired(
        self,
        tenant_id: str,
        query: str,
        policy_id: str | None = None,
        allowed_policy_ids: list[str] | None = None,
        top_k: int = 8,
    ) -> list[VectorSearchResult]:
        base_filters = build_policy_scope_filter(
            tenant_id=tenant_id,
            policy_id=policy_id,
            allowed_policy_ids=allowed_policy_ids,
        )
        primary = self.hybrid.retrieve(tenant_id, query, top_k=top_k, filters=base_filters)

        excl_filters = build_policy_scope_filter(
            tenant_id=tenant_id,
            policy_id=policy_id,
            allowed_policy_ids=allowed_policy_ids,
            chunk_role="exclusion",
        )
        exclusions = self.hybrid.retrieve(tenant_id, f"{query} exclusion not covered", top_k=4, filters=excl_filters)

        end_filters = build_policy_scope_filter(
            tenant_id=tenant_id,
            policy_id=policy_id,
            allowed_policy_ids=allowed_policy_ids,
            chunk_role="endorsement",
        )
        endorsements = self.hybrid.retrieve(tenant_id, f"{query} endorsement rider amendment", top_k=4, filters=end_filters)

        merged: dict[str, VectorSearchResult] = {}
        for item in primary + exclusions + endorsements:
            if item.id not in merged or item.score > merged[item.id].score:
                merged[item.id] = item
        results = list(merged.values())
        results.sort(key=lambda r: r.score, reverse=True)
        return results
