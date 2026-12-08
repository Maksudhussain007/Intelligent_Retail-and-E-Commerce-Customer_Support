"""Standard Multi-Agent RAG workflow via LangGraph GraphExecutor."""

from typing import Any

from src.orchestration.langgraph.agent_state import AgentState
from src.orchestration.langgraph.graph_executor import GraphExecutor


class RAGWorkflow:
    def __init__(self, store=None, embedder=None, llm=None) -> None:
        self.executor = GraphExecutor(store=store, embedder=embedder, llm=llm)

    def run(self, state: AgentState, thread_id: str | None = None) -> dict[str, Any]:
        return self.executor.run(state, thread_id=thread_id)
