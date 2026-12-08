"""Ingestion workflow coordinating DocumentIngestionAgent."""

from typing import Any

from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent


class IngestionWorkflow:
    def __init__(self) -> None:
        self.agent = DocumentIngestionAgent()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).model_dump()
