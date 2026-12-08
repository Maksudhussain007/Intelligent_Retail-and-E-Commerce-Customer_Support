"""Semantic, conditional, fallback, and model routers."""

from src.core.constants import IntentType


class SemanticRouter:
    def route(self, query: str) -> str:
        q = query.lower()
        if "claim" in q and ("eligible" in q or "document" in q):
            return "claims_workflow"
        if "coverage" in q or "exclusion" in q:
            return "coverage_analysis_workflow"
        return "rag_workflow"


class ConditionalRouter:
    @staticmethod
    def select_branch(condition: bool, true_branch: str, false_branch: str) -> str:
        return true_branch if condition else false_branch


class FallbackRouter:
    @staticmethod
    def fallback(primary_failed: bool) -> str:
        return "human_escalation" if primary_failed else "continue"


class ModelRouter:
    def select_model(self, complexity: str = "standard") -> str:
        return "gpt-4o" if complexity == "complex" else "gpt-4o-mini"
