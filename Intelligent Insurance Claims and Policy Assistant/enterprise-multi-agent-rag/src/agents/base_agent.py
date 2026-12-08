"""Base agent abstraction with timing, tracing, and optional LLM access."""

import time
from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, Field


class AgentResult(BaseModel):
    agent_name: str
    success: bool = True
    output: dict[str, Any] = Field(default_factory=dict)
    latency_ms: float = 0.0
    error: str | None = None


class BaseAgent(ABC):
    name: str = "base_agent"

    def execute(self, payload: dict[str, Any]) -> AgentResult:
        start = time.perf_counter()
        try:
            out = self.run(payload)
            elapsed = round((time.perf_counter() - start) * 1000.0, 2)
            return AgentResult(agent_name=self.name, success=True, output=out, latency_ms=elapsed)
        except Exception as exc:
            elapsed = round((time.perf_counter() - start) * 1000.0, 2)
            return AgentResult(agent_name=self.name, success=False, error=str(exc), latency_ms=elapsed)

    @abstractmethod
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError
