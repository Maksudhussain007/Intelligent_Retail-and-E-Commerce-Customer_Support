from typing import Any
from pydantic import BaseModel, Field


class AgentExecutionResponse(BaseModel):
    id: str
    workflow_name: str
    intent: str | None = None
    status: str
    confidence_score: float | None = None
    escalated_to_human: bool = False
    escalation_reason: str | None = None
    latency_ms: float = 0.0
    steps_trace: list[dict[str, Any]] = Field(default_factory=list)
    citations_json: list[dict[str, Any]] = Field(default_factory=list)

    model_config = {"from_attributes": True}
