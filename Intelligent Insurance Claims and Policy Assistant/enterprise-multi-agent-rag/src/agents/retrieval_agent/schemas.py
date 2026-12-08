from typing import Any
from pydantic import BaseModel, Field


class RetrievalAgentOutput(BaseModel):
    strategy_used: str
    chunks: list[dict[str, Any]] = Field(default_factory=list)
    total_retrieved: int = 0
