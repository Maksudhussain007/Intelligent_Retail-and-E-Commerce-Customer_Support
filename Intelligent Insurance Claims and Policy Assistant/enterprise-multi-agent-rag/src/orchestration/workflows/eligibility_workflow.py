"""Eligibility verification workflow combining deterministic rules + checklist."""

from typing import Any

from src.domain.insurance.claim_checklist import ClaimChecklistValidator
from src.domain.insurance.eligibility_engine import EligibilityEngine
from src.domain.insurance.schemas import EligibilityCheckInput


class EligibilityWorkflow:
    def __init__(self) -> None:
        self.engine = EligibilityEngine()
        self.checklist = ClaimChecklistValidator()

    def run(
        self,
        eligibility_input: EligibilityCheckInput,
        claim_type: str,
        submitted_categories: list[str],
    ) -> dict[str, Any]:
        chk = self.checklist.evaluate(claim_type, submitted_categories)
        elig_in = eligibility_input.model_copy(update={"required_documents_complete": chk.is_complete})
        elig_res = self.engine.verify(elig_in)
        return {
            "checklist": chk.model_dump(),
            "eligibility": elig_res.model_dump(),
        }
