from pydantic import BaseModel, Field


class QueryUnderstandingOutput(BaseModel):
    original_query: str
    rewritten_query: str
    expanded_queries: list[str] = Field(default_factory=list)
    sub_queries: list[str] = Field(default_factory=list)
    entities: dict = Field(default_factory=dict)
    query_type: str = "general_policy"
    needs_coverage_and_exclusions: bool = True
