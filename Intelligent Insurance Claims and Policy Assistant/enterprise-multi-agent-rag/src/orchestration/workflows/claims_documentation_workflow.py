"""Claims documentation workflow."""

from src.domain.insurance.claim_checklist import ClaimChecklistValidator


class ClaimsDocumentationWorkflow:
    def __init__(self) -> None:
        self.validator = ClaimChecklistValidator()

    def run(self, claim_type: str, submitted_categories: list[str]) -> dict:
        return self.validator.evaluate(claim_type, submitted_categories).model_dump()
