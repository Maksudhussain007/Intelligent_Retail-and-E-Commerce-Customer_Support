from typing import Any
from pydantic import BaseModel, Field


class ValidationAgentOutput(BaseModel):
    is_valid: bool
    faithfulness_score: float
    citation_valid: bool
    answer_relevance_score: float
    context_relevance_score: float
    confidence_score: float
    should_retry: bool = False
    escalate_to_human: bool = False
    escalation_reason: str | None = None
    issues: list[str] = Field(default_factory=list)
