from typing import Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=4000)
    conversation_id: str | None = None
    policy_id: str | None = None
    stream: bool = False


class ChatResponse(BaseModel):
    conversation_id: str
    message_id: str
    execution_id: str
    answer: str
    citations: list[dict[str, Any]] = Field(default_factory=list)
    confidence_score: float = 0.0
    abstained: bool = False
    escalation_flag: bool = False
    escalation_reason: str | None = None
    intent: str | None = None
