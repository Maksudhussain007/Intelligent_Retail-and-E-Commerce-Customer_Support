"""Conditional edge routing functions for LangGraph."""

from src.orchestration.langgraph.agent_state import AgentState


def route_after_supervisor(state: AgentState) -> str:
    if not state.get("is_in_scope", True):
        return "end"
    return "query_understanding"


def route_after_validation(state: AgentState) -> str:
    val = state.get("validation_results", {})
    retry_count = int(state.get("retry_count", 0))
    max_retries = int(state.get("max_retries", 2))
    if val.get("should_retry") and retry_count <= max_retries and not state.get("abstained"):
        return "retry_retrieval"
    return "end"
