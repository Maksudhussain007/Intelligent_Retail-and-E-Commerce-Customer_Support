from typing import Any
from pydantic import BaseModel, Field


class AnswerGenerationOutput(BaseModel):
    answer: str
    citations: list[dict[str, Any]] = Field(default_factory=list)
    abstained: bool = False
    generation_mode: str = "extractive_fallback"
    provider_status: str = ""
    structured_data: dict[str, Any] | None = None
    tokens_used: int = 0
    estimated_cost_usd: float = 0.0
