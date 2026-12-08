"""Unit tests for deterministic EligibilityEngine."""

from datetime import date

from src.domain.insurance.eligibility_engine import EligibilityEngine
from src.domain.insurance.schemas import EligibilityCheckInput


def _base_input(**overrides):
    data = dict(
        policy_status="active",
        effective_date=date(2026, 1, 1),
        expiry_date=date(2026, 12, 31),
        incident_date=date(2026, 6, 1),
        reported_date=date(2026, 6, 5),
        waiting_period_days=30,
        reporting_deadline_days=30,
        claimed_amount=4000.0,
        coverage_limit=50000.0,
        deductible=500.0,
        claimant_name="Jane Policyholder",
        named_insureds=["Jane Policyholder"],
        required_documents_complete=True,
    )
    data.update(overrides)
    return EligibilityCheckInput(**data)


def test_eligibility_passes_when_all_rules_satisfied():
    res = EligibilityEngine().verify(_base_input())
    assert res.is_eligible is True
    assert res.payout.estimated_payout == 3500.0


def test_eligibility_fails_outside_policy_term_or_waiting_period():
    expired = EligibilityEngine().verify(_base_input(incident_date=date(2027, 2, 1), reported_date=date(2027, 2, 2)))
    assert expired.is_eligible is False
    assert expired.policy_active_on_loss_date is False

    waiting = EligibilityEngine().verify(_base_input(incident_date=date(2026, 1, 10), reported_date=date(2026, 1, 11)))
    assert waiting.is_eligible is False
    assert waiting.within_waiting_period is True
