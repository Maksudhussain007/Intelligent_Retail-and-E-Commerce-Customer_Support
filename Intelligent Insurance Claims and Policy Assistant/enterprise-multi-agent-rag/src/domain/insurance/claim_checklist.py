"""Configurable required-document checklist validator per claim type."""

from src.core.settings import get_settings
from src.domain.insurance.schemas import ChecklistItemResult, ClaimChecklistResult


class ClaimChecklistValidator:
    def __init__(self) -> None:
        cfg = get_settings().yaml_config
        self.claim_types_cfg: dict = cfg.get("claim_types", {})

    def evaluate(
        self,
        claim_type: str,
        submitted_categories: list[str],
        inconsistent_categories: set[str] | None = None,
    ) -> ClaimChecklistResult:
        type_cfg = self.claim_types_cfg.get(claim_type, {})
        required = type_cfg.get("required_documents", ["claim_form", "id_document"])
        optional = type_cfg.get("optional_documents", [])

        submitted_set = {c.lower().strip() for c in submitted_categories}
        inconsistent = {c.lower().strip() for c in (inconsistent_categories or set())}

        items: list[ChecklistItemResult] = []
        missing_required: list[str] = []

        for cat in required:
            is_present = cat in submitted_set
            if not is_present:
                status = "missing"
                missing_required.append(cat)
            elif cat in inconsistent:
                status = "inconsistent"
            else:
                status = "present"
            items.append(
                ChecklistItemResult(
                    document_category=cat,
                    is_required=True,
                    is_present=is_present,
                    status=status,
                    details=None if status == "present" else f"Document '{cat}' is {status}.",
                )
            )

        for cat in optional:
            is_present = cat in submitted_set
            items.append(
                ChecklistItemResult(
                    document_category=cat,
                    is_required=False,
                    is_present=is_present,
                    status="present" if is_present else "optional_not_provided",
                )
            )

        return ClaimChecklistResult(
            claim_type=claim_type,
            is_complete=len(missing_required) == 0 and len(inconsistent) == 0,
            items=items,
            missing_required=missing_required,
        )
