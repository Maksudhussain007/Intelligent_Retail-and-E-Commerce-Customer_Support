"""Unit tests for ClaimChecklistValidator."""

from src.domain.insurance.claim_checklist import ClaimChecklistValidator


def test_claim_checklist_detects_missing_required_documents():
    res = ClaimChecklistValidator().evaluate("auto_accident", ["claim_form", "police_report"])
    assert res.is_complete is False
    assert "repair_estimate" in res.missing_required
    assert "id_document" in res.missing_required


def test_claim_checklist_passes_when_all_required_present():
    res = ClaimChecklistValidator().evaluate(
        "auto_accident", ["claim_form", "police_report", "repair_estimate", "id_document"]
    )
    assert res.is_complete is True
    assert res.missing_required == []
