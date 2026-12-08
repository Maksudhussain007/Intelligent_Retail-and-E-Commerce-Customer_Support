from pydantic import BaseModel, Field


class IndexingAgentOutput(BaseModel):
    strategy_used: str
    total_chunks: int
    indexed_ids: list[str] = Field(default_factory=list)
    index_valid: bool = True
    collection_name: str
