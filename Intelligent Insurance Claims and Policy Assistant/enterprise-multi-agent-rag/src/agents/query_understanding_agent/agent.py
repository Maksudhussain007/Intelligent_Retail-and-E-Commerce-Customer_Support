"""Agent 04: Query Understanding Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.query_understanding_agent.query_classifier import (
    EntityExtractor,
    QueryClassifier,
    QueryDecomposer,
    QueryExpander,
    QueryRewriter,
)
from src.agents.query_understanding_agent.schemas import QueryUnderstandingOutput


class QueryUnderstandingAgent(BaseAgent):
    name = "query_understanding_agent"

    def __init__(self) -> None:
        self.classifier = QueryClassifier()
        self.rewriter = QueryRewriter()
        self.expander = QueryExpander()
        self.decomposer = QueryDecomposer()
        self.extractor = EntityExtractor()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = str(payload.get("query", ""))
        summary = str(payload.get("conversation_summary", ""))
        qtype = self.classifier.classify(query)
        entities = self.extractor.extract(query)
        rewritten = self.rewriter.rewrite(query, summary)
        expanded = self.expander.expand(rewritten)
        sub_queries = self.decomposer.decompose(rewritten)
        return QueryUnderstandingOutput(
            original_query=query,
            rewritten_query=rewritten,
            expanded_queries=expanded,
            sub_queries=sub_queries,
            entities=entities,
            query_type=qtype,
            needs_coverage_and_exclusions=(qtype == "coverage_and_exclusion"),
        ).model_dump()
