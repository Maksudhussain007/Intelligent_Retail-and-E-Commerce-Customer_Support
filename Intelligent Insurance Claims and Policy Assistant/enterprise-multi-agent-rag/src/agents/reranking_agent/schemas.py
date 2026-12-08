from typing import Any
from pydantic import BaseModel, Field


class RerankingAgentOutput(BaseModel):
    reranked_chunks: list[dict[str, Any]] = Field(default_factory=list)
    compressed_context: str = ""
    endorsements_present: bool = False
