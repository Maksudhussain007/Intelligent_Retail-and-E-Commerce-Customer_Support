"""End-to-end Claims Workflow: Checklist + Deterministic Eligibility + Coverage Analysis + Escalation."""

from typing import Any

from src.core.constants import CoverageVerdict
from src.core.settings import get_settings
from src.domain.insurance.anomaly_indicators import AnomalyIndicatorDetector
from src.domain.insurance.schemas import EligibilityCheckInput
from src.orchestration.workflows.coverage_analysis_workflow import CoverageAnalysisWorkflow
from src.orchestration.workflows.eligibility_workflow import EligibilityWorkflow
from src.utils.date_utils import days_between


class ClaimsWorkflow:
    def __init__(self, store=None, embedder=None) -> None:
        self.eligibility_wf = EligibilityWorkflow()
        self.coverage_wf = CoverageAnalysisWorkflow(store=store, embedder=embedder)
        self.anomaly = AnomalyIndicatorDetector()

    def run(
        self,
        tenant_id: str,
        policy_id: str,
        claim_type: str,
        incident_description: str,
        submitted_categories: list[str],
        eligibility_input: EligibilityCheckInput,
        consistency_issues: list[str] | None = None,
    ) -> dict[str, Any]:
        elig_bundle = self.eligibility_wf.run(eligibility_input, claim_type, submitted_categories)
        cov = self.coverage_wf.run(
            tenant_id=tenant_id,
            policy_id=policy_id,
            incident_description=incident_description,
        )
        indicators = self.anomaly.detect(
            claimed_amount=eligibility_input.claimed_amount,
            coverage_limit=eligibility_input.coverage_limit,
            reporting_lag_days=days_between(eligibility_input.incident_date, eligibility_input.reported_date),
            days_since_inception=days_between(eligibility_input.effective_date, eligibility_input.incident_date),
            consistency_issues=consistency_issues or [],
        )

        settings = get_settings()
        esc_reasons: list[str] = []
        if cov["confidence_score"] < settings.MIN_CONFIDENCE_THRESHOLD:
            esc_reasons.append("Low coverage confidence score")
        if eligibility_input.claimed_amount > settings.HIGH_VALUE_CLAIM_THRESHOLD:
            esc_reasons.append("High-value claim exceeds threshold")
        if cov["verdict"] in (CoverageVerdict.NEEDS_HUMAN_REVIEW.value, CoverageVerdict.PARTIALLY_COVERED.value, CoverageVerdict.LIKELY_EXCLUDED.value):
            esc_reasons.append(f"Coverage verdict '{cov['verdict']}' requires adjuster review")
        if indicators:
            esc_reasons.append("Document or claim indicators flagged for human review")

        return {
            "checklist": elig_bundle["checklist"],
            "eligibility": elig_bundle["eligibility"],
            "coverage_analysis": cov,
            "indicators": indicators,
            "requires_human_review": len(esc_reasons) > 0,
            "escalation_reason": "; ".join(esc_reasons) if esc_reasons else None,
        }
