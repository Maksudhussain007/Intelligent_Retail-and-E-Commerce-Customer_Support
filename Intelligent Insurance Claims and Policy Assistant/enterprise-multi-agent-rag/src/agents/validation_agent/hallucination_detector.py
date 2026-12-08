"""Validation helpers: hallucination, faithfulness, accuracy, relevance, citations, confidence, retry, escalation."""

import re
from typing import Any

from src.core.settings import get_settings


class FaithfulnessChecker:
    def score(self, answer: str, context_chunks: list[dict[str, Any]]) -> float:
        if not context_chunks:
            return 1.0 if "cannot answer" in answer.lower() or "insufficient" in answer.lower() else 0.2
        ctx_text = " ".join((c.get("content") or "") for c in context_chunks).lower()
        ctx_tokens = set(re.findall(r"[a-z0-9]{4,}", ctx_text))
        ans_tokens = set(re.findall(r"[a-z0-9]{4,}", answer.lower()))
        if not ans_tokens:
            return 0.5
        overlap = len(ans_tokens & ctx_tokens) / max(1, min(len(ans_tokens), 40))
        return round(min(1.0, max(0.3, overlap)), 3)


class HallucinationDetector:
    def __init__(self) -> None:
        self.faithfulness = FaithfulnessChecker()

    def is_hallucinated(self, answer: str, context_chunks: list[dict[str, Any]]) -> bool:
        return self.faithfulness.score(answer, context_chunks) < 0.35


class FactualAccuracyChecker:
    def check(self, answer: str, context_chunks: list[dict[str, Any]]) -> bool:
        return not HallucinationDetector().is_hallucinated(answer, context_chunks)


class AnswerRelevanceChecker:
    def score(self, query: str, answer: str) -> float:
        q_tokens = set(re.findall(r"[a-z0-9]{3,}", query.lower()))
        a_tokens = set(re.findall(r"[a-z0-9]{3,}", answer.lower()))
        if not q_tokens:
            return 0.8
        return round(min(1.0, len(q_tokens & a_tokens) / len(q_tokens) + 0.35), 3)


class ContextRelevanceChecker:
    def score(self, query: str, context_chunks: list[dict[str, Any]]) -> float:
        if not context_chunks:
            return 0.0
        scores = [float(c.get("score", 0.5)) for c in context_chunks]
        return round(min(1.0, sum(scores) / len(scores)), 3)


class CitationValidator:
    def validate(self, abstained: bool, citations: list[dict[str, Any]]) -> bool:
        if abstained:
            return True
        return len(citations) > 0


class ConfidenceScorer:
    def score(self, faithfulness: float, ans_rel: float, ctx_rel: float, citation_valid: bool) -> float:
        base = 0.45 * faithfulness + 0.25 * ans_rel + 0.20 * ctx_rel + (0.10 if citation_valid else 0.0)
        return round(min(1.0, max(0.0, base)), 3)


class ResponseQualityChecker:
    def check(self, answer: str) -> list[str]:
        issues: list[str] = []
        if len(answer.strip()) < 20:
            issues.append("Response is unexpectedly short.")
        return issues


class RetryController:
    def should_retry(self, confidence: float, retry_count: int, max_retries: int = 2) -> bool:
        return confidence < 0.50 and retry_count < max_retries


class HumanEscalationEvaluator:
    def evaluate(
        self,
        confidence: float,
        abstained: bool,
        claimed_amount: float | None = None,
        has_exclusion_dispute: bool = False,
    ) -> tuple[bool, str | None]:
        settings = get_settings()
        if abstained:
            return True, "Insufficient policy evidence; human adjuster review required."
        if confidence < settings.MIN_CONFIDENCE_THRESHOLD:
            return True, f"Confidence score {confidence:.2f} below threshold {settings.MIN_CONFIDENCE_THRESHOLD:.2f}."
        if claimed_amount is not None and claimed_amount > settings.HIGH_VALUE_CLAIM_THRESHOLD:
            return True, f"Claimed amount ${claimed_amount:,.2f} exceeds high-value threshold ${settings.HIGH_VALUE_CLAIM_THRESHOLD:,.2f}."
        if has_exclusion_dispute:
            return True, "Potential policy exclusion dispute requires licensed adjuster review."
        return False, None
