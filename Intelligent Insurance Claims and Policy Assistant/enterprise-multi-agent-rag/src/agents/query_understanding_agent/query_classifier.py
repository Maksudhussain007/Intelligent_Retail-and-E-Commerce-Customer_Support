"""Query classifier, rewriter, expander, decomposer, entity extractor, contextual builder, and HyDE."""

import re
from typing import Any

from src.domain.insurance.glossary import InsuranceGlossary


class QueryClassifier:
    def classify(self, query: str) -> str:
        q = query.lower()
        if any(w in q for w in ("covered", "coverage", "exclusion", "excluded", "endorsement", "peril")):
            return "coverage_and_exclusion"
        if any(w in q for w in ("deductible", "excess", "limit", "sub-limit", "copay", "co-pay")):
            return "limits_and_deductibles"
        if any(w in q for w in ("document", "checklist", "eligible", "waiting period")):
            return "claims_and_eligibility"
        return "general_policy"


class EntityExtractor:
    POLICY_RE = re.compile(r"\b([A-Z]{2,6}-\d{3,10})\b")
    AMOUNT_RE = re.compile(r"\$\s*([0-9,]+(?:\.[0-9]{2})?)")
    DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

    def extract(self, query: str) -> dict[str, Any]:
        entities: dict[str, Any] = {}
        pol = self.POLICY_RE.findall(query)
        if pol:
            entities["policy_numbers"] = pol
        amts = self.AMOUNT_RE.findall(query)
        if amts:
            entities["amounts"] = [float(a.replace(",", "")) for a in amts]
        dates = self.DATE_RE.findall(query)
        if dates:
            entities["dates"] = dates
        return entities


class QueryRewriter:
    def rewrite(self, query: str, conversation_summary: str = "") -> str:
        q = query.strip()
        if conversation_summary and len(q.split()) < 6:
            return f"{q} (Context: {conversation_summary[:180]})"
        return q


class QueryExpander:
    def __init__(self) -> None:
        self.glossary = InsuranceGlossary()

    def expand(self, query: str) -> list[str]:
        synonyms = self.glossary.expand_query_terms(query)
        if not synonyms:
            return [query]
        return [query, f"{query} {' '.join(synonyms[:4])}"]


class QueryDecomposer:
    def decompose(self, query: str) -> list[str]:
        parts = [p.strip() for p in re.split(r"\band also\b|\?|\;", query, flags=re.IGNORECASE) if p.strip()]
        return parts if len(parts) > 1 else [query]


class ContextualQueryBuilder:
    def build(self, rewritten: str, entities: dict[str, Any]) -> str:
        return rewritten


class HyDEGenerator:
    def generate_hypothetical_doc(self, query: str) -> str:
        return f"Insurance policy clause addressing: {query}"
