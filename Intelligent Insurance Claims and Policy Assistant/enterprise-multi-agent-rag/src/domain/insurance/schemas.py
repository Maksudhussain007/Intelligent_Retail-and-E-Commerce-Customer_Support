"""Pydantic schemas for insurance domain analysis, eligibility, checklists, and payouts."""

from datetime import date
from typing import Any

from pydantic import BaseModel, Field

from src.core.constants import CoverageVerdict


class ClauseCitationSchema(BaseModel):
    document_name: str
    section: str = "General"
    clause_number: str | None = None
    page_number: int = 1
    excerpt: str = ""
    chunk_role: str = "general"


class PayoutCalculationResult(BaseModel):
    claimed_amount: float
    deductible_applied: float
    co_pay_applied: float
    coinsurance_applied: float
    coverage_limit: float
    capped_by_limit: bool
    estimated_payout: float
    breakdown: dict[str, float] = Field(default_factory=dict)


class EligibilityCheckInput(BaseModel):
    policy_status: str
    effective_date: date
    expiry_date: date
    incident_date: date
    reported_date: date
    waiting_period_days: int = 0
    reporting_deadline_days: int = 30
    claimed_amount: float
    coverage_limit: float
    deductible: float = 0.0
    co_pay: float = 0.0
    coinsurance_rate: float = 0.0
    claimant_name: str
    named_insureds: list[str] = Field(default_factory=list)
    required_documents_complete: bool = True


class EligibilityCheckResult(BaseModel):
    is_eligible: bool
    policy_active_on_loss_date: bool
    within_waiting_period: bool
    within_reporting_deadline: bool
    within_coverage_limit: bool
    insured_party_verified: bool
    required_documents_complete: bool
    payout: PayoutCalculationResult
    reasons: list[str] = Field(default_factory=list)


class ChecklistItemResult(BaseModel):
    document_category: str
    is_required: bool
    is_present: bool
    status: str  # present | missing | expired | inconsistent
    details: str | None = None


class ClaimChecklistResult(BaseModel):
    claim_type: str
    is_complete: bool
    items: list[ChecklistItemResult]
    missing_required: list[str] = Field(default_factory=list)


class CoverageAnalysisResult(BaseModel):
    verdict: CoverageVerdict
    confidence_score: float
    applicable_coverages: list[dict[str, Any]] = Field(default_factory=list)
    applicable_exclusions: list[dict[str, Any]] = Field(default_factory=list)
    applicable_endorsements: list[dict[str, Any]] = Field(default_factory=list)
    conditions: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    citations: list[ClauseCitationSchema] = Field(default_factory=list)
    summary: str
    disclaimer: str
