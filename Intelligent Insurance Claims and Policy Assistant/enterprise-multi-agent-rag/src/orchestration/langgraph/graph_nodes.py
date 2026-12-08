"""LangGraph nodes wrapping the cooperating agents."""

from typing import Any

from src.agents.answer_generation_agent.agent import AnswerGenerationAgent
from src.agents.query_understanding_agent.agent import QueryUnderstandingAgent
from src.agents.reranking_agent.agent import RerankingAgent
from src.agents.retrieval_agent.agent import RetrievalAgent
from src.agents.supervisor_agent.agent import SupervisorAgent
from src.agents.validation_agent.agent import ValidationAgent
from src.orchestration.langgraph.agent_state import AgentState


class GraphNodes:
    def __init__(self, store=None, embedder=None, llm=None) -> None:
        self.supervisor = SupervisorAgent()
        self.query_agent = QueryUnderstandingAgent()
        self.retrieval_agent = RetrievalAgent(store=store, embedder=embedder)
        self.reranking_agent = RerankingAgent()
        self.generation_agent = AnswerGenerationAgent(llm=llm)
        self.validation_agent = ValidationAgent()

    @staticmethod
    def _append_trace(state: AgentState, agent_name: str, res_dict: dict[str, Any], latency_ms: float) -> list[dict[str, Any]]:
        trace = list(state.get("execution_trace", []))
        trace.append({"agent": agent_name, "latency_ms": latency_ms, "summary": {k: v for k, v in res_dict.items() if k not in ("chunks", "reranked_chunks", "compressed_context")}})
        return trace

    def supervisor_node(self, state: AgentState) -> dict[str, Any]:
        res = self.supervisor.execute({"query": state.get("query", "")})
        out = res.output
        updates: dict[str, Any] = {
            "intent": out.get("intent", "policy_question"),
            "is_in_scope": out.get("is_in_scope", True),
            "execution_trace": self._append_trace(state, "supervisor_agent", out, res.latency_ms),
        }
        if not out.get("is_in_scope", True):
            updates["draft_answer"] = out.get("refusal_message", "Out of scope.")
            updates["citations"] = []
            updates["abstained"] = True
            updates["confidence_score"] = 1.0
        return updates

    def query_understanding_node(self, state: AgentState) -> dict[str, Any]:
        res = self.query_agent.execute(
            {
                "query": state.get("query", ""),
                "conversation_summary": state.get("conversation_summary", ""),
            }
        )
        out = res.output
        return {
            "rewritten_query": out.get("rewritten_query", state.get("query", "")),
            "expanded_queries": out.get("expanded_queries", []),
            "needs_coverage_and_exclusions": out.get("needs_coverage_and_exclusions", True),
            "execution_trace": self._append_trace(state, "query_understanding_agent", out, res.latency_ms),
        }

    def retrieval_node(self, state: AgentState) -> dict[str, Any]:
        retry = int(state.get("retry_count", 0))
        q = state.get("rewritten_query") or state.get("query", "")
        if retry > 0 and state.get("expanded_queries"):
            q = state["expanded_queries"][-1]
        res = self.retrieval_agent.execute(
            {
                "tenant_id": state.get("tenant_id", ""),
                "query": q,
                "policy_id": state.get("policy_id"),
                "allowed_policy_ids": state.get("allowed_policy_ids"),
                "needs_coverage_and_exclusions": state.get("needs_coverage_and_exclusions", True),
                "top_k": 10 + retry * 4,
            }
        )
        out = res.output
        return {
            "retrieved_chunks": out.get("chunks", []),
            "execution_trace": self._append_trace(state, "retrieval_agent", {"total_retrieved": out.get("total_retrieved", 0), "strategy": out.get("strategy_used")}, res.latency_ms),
        }

    def reranking_node(self, state: AgentState) -> dict[str, Any]:
        res = self.reranking_agent.execute(
            {
                "query": state.get("rewritten_query") or state.get("query", ""),
                "chunks": state.get("retrieved_chunks", []),
                "top_n": 6,
            }
        )
        out = res.output
        return {
            "reranked_chunks": out.get("reranked_chunks", []),
            "compressed_context": out.get("compressed_context", ""),
            "endorsements_present": out.get("endorsements_present", False),
            "execution_trace": self._append_trace(state, "reranking_agent", {"reranked_count": len(out.get("reranked_chunks", [])), "endorsements_present": out.get("endorsements_present")}, res.latency_ms),
        }

    def generation_node(self, state: AgentState) -> dict[str, Any]:
        res = self.generation_agent.execute(
            {
                "query": state.get("query", ""),
                "reranked_chunks": state.get("reranked_chunks", []),
                "compressed_context": state.get("compressed_context", ""),
            }
        )
        out = res.output
        return {
            "draft_answer": out.get("answer", ""),
            "citations": out.get("citations", []),
            "abstained": out.get("abstained", False),
            "execution_trace": self._append_trace(state, "answer_generation_agent", {"abstained": out.get("abstained", False), "citation_count": len(out.get("citations", []))}, res.latency_ms),
        }

    def validation_node(self, state: AgentState) -> dict[str, Any]:
        retry_count = int(state.get("retry_count", 0))
        res = self.validation_agent.execute(
            {
                "query": state.get("query", ""),
                "answer": state.get("draft_answer", ""),
                "reranked_chunks": state.get("reranked_chunks", []),
                "citations": state.get("citations", []),
                "abstained": state.get("abstained", False),
                "retry_count": retry_count,
                "claimed_amount": state.get("claimed_amount"),
            }
        )
        out = res.output
        should_retry = bool(out.get("should_retry", False)) and retry_count < int(state.get("max_retries", 2))
        return {
            "validation_results": out,
            "confidence_score": float(out.get("confidence_score", 0.0)),
            "escalation_flag": bool(out.get("escalate_to_human", False)),
            "escalation_reason": out.get("escalation_reason"),
            "retry_count": retry_count + (1 if should_retry else 0),
            "execution_trace": self._append_trace(state, "validation_agent", out, res.latency_ms),
        }
