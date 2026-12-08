"""Indexing workflow coordinating IndexingAgent."""

from typing import Any

from src.agents.indexing_agent.agent import IndexingAgent


class IndexingWorkflow:
    def __init__(self, store=None, embedder=None) -> None:
        self.agent = IndexingAgent(store=store, embedder=embedder)

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).model_dump()
