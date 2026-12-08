"""LangGraph executor running the compiled Multi-Agent RAG graph."""

import uuid
from typing import Any

from src.orchestration.langgraph.agent_state import AgentState
from src.orchestration.langgraph.graph_builder import build_rag_graph


class GraphExecutor:
    def __init__(self, store=None, embedder=None, llm=None) -> None:
        self.graph = build_rag_graph(store=store, embedder=embedder, llm=llm)

    def run(self, initial_state: AgentState, thread_id: str | None = None) -> dict[str, Any]:
        tid = thread_id or str(uuid.uuid4())
        state: AgentState = {
            "retry_count": 0,
            "max_retries": 2,
            "execution_trace": [],
            **initial_state,
        }
        return self.graph.invoke(state, config={"configurable": {"thread_id": tid}})
