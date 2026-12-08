"""Agent 08: Validation Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.validation_agent.hallucination_detector import (
    AnswerRelevanceChecker,
    CitationValidator,
    ConfidenceScorer,
    ContextRelevanceChecker,
    FaithfulnessChecker,
    HumanEscalationEvaluator,
    ResponseQualityChecker,
    RetryController,
)
from src.agents.validation_agent.schemas import ValidationAgentOutput


class ValidationAgent(BaseAgent):
    name = "validation_agent"

    def __init__(self) -> None:
        self.faithfulness = FaithfulnessChecker()
        self.ans_rel = AnswerRelevanceChecker()
        self.ctx_rel = ContextRelevanceChecker()
        self.cit_val = CitationValidator()
        self.conf_scorer = ConfidenceScorer()
        self.quality = ResponseQualityChecker()
        self.retry = RetryController()
        self.escalation = HumanEscalationEvaluator()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = str(payload.get("query", ""))
        answer = str(payload.get("answer", ""))
        chunks = list(payload.get("reranked_chunks", []))
        citations = list(payload.get("citations", []))
        abstained = bool(payload.get("abstained", False))
        retry_count = int(payload.get("retry_count", 0))
        claimed_amount = payload.get("claimed_amount")
        has_excl = any(c.get("chunk_role") == "exclusion" for c in chunks)

        f_score = self.faithfulness.score(answer, chunks)
        a_score = self.ans_rel.score(query, answer)
        c_score = self.ctx_rel.score(query, chunks)
        cit_ok = self.cit_val.validate(abstained, citations)
        conf = self.conf_scorer.score(f_score, a_score, c_score, cit_ok)
        issues = self.quality.check(answer)
        if not cit_ok:
            issues.append("Missing citations for non-abstained answer.")

        should_retry = self.retry.should_retry(conf, retry_count)
        escalate, esc_reason = self.escalation.evaluate(
            confidence=conf,
            abstained=abstained,
            claimed_amount=float(claimed_amount) if claimed_amount is not None else None,
            has_exclusion_dispute=has_excl and conf < 0.75,
        )

        return ValidationAgentOutput(
            is_valid=(cit_ok and f_score >= 0.35 and not issues),
            faithfulness_score=f_score,
            citation_valid=cit_ok,
            answer_relevance_score=a_score,
            context_relevance_score=c_score,
            confidence_score=conf,
            should_retry=should_retry,
            escalate_to_human=escalate,
            escalation_reason=esc_reason,
            issues=issues,
        ).model_dump()
