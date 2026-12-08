"""Claim checklist tool wrapping ClaimChecklistValidator."""

from typing import Any

from src.domain.insurance.claim_checklist import ClaimChecklistValidator
from src.tools.base_tool import BaseTool


class ClaimChecklistTool(BaseTool):
    name = "claim_checklist"
    description = "Evaluate submitted claim documents against required documents for a claim type."

    def __init__(self) -> None:
        self._validator = ClaimChecklistValidator()

    def run(self, **kwargs: Any) -> dict[str, Any]:
        res = self._validator.evaluate(
            claim_type=str(kwargs.get("claim_type", "property_damage")),
            submitted_categories=list(kwargs.get("submitted_categories", [])),
        )
        return res.model_dump()
