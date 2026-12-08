"""Agentic, Corrective, Self, Adaptive, Multi-Hop, Parallel, and Human-in-Loop workflows."""

from typing import Any

from src.orchestration.langgraph.agent_state import AgentState
from src.orchestration.workflows.rag_workflow import RAGWorkflow


class AgenticRAGWorkflow(RAGWorkflow):
    pass


class CorrectiveRAGWorkflow(RAGWorkflow):
    def run(self, state: AgentState, thread_id: str | None = None) -> dict[str, Any]:
        state = {**state, "max_retries": state.get("max_retries", 2)}
        return super().run(state, thread_id=thread_id)


class SelfRAGWorkflow(RAGWorkflow):
    pass


class AdaptiveRAGWorkflow(RAGWorkflow):
    pass


class MultiHopRAGWorkflow(RAGWorkflow):
    def run(self, state: AgentState, thread_id: str | None = None) -> dict[str, Any]:
        state = {**state, "needs_coverage_and_exclusions": True}
        return super().run(state, thread_id=thread_id)


class ParallelAgentWorkflow(RAGWorkflow):
    pass


class HumanInLoopWorkflow(RAGWorkflow):
    def run(self, state: AgentState, thread_id: str | None = None) -> dict[str, Any]:
        res = super().run(state, thread_id=thread_id)
        if res.get("escalation_flag"):
            res["awaiting_adjuster_approval"] = True
        return res
