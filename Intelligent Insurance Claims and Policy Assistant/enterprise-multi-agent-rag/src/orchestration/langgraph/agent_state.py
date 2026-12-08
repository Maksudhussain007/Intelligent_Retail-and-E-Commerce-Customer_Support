"""Typed shared AgentState for LangGraph multi-agent orchestration."""

from typing import Any, TypedDict


class AgentState(TypedDict, total=False):
    tenant_id: str
    user_id: str
    role: str
    policy_id: str | None
    allowed_policy_ids: list[str] | None
    conversation_id: str | None
    conversation_summary: str
    query: str
    intent: str
    is_in_scope: bool
    rewritten_query: str
    expanded_queries: list[str]
    needs_coverage_and_exclusions: bool
    retrieved_chunks: list[dict[str, Any]]
    reranked_chunks: list[dict[str, Any]]
    compressed_context: str
    endorsements_present: bool
    draft_answer: str
    citations: list[dict[str, Any]]
    abstained: bool
    validation_results: dict[str, Any]
    confidence_score: float
    retry_count: int
    max_retries: int
    escalation_flag: bool
    escalation_reason: str | None
    claimed_amount: float | None
    execution_trace: list[dict[str, Any]]
    error: str | None
