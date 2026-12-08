from datetime import date
from pydantic import BaseModel, Field


class ClaimCreateRequest(BaseModel):
    policy_id: str
    claim_type: str
    incident_date: date
    reported_date: date
    incident_description: str = Field(min_length=5)
    claimed_amount: float = Field(gt=0)


class AdjusterDecisionRequest(BaseModel):
    decision: str  # approve | modify | reject | request_info
    approved_amount: float | None = None
    overrode_ai_recommendation: bool = False
    rationale: str = Field(min_length=3)


class ClaimResponse(BaseModel):
    id: str
    claim_number: str
    policy_id: str
    claim_type: str
    incident_date: date
    reported_date: date
    incident_description: str
    claimed_amount: float
    recommended_payout: float | None = None
    status: str
    requires_human_review: bool
    escalation_reason: str | None = None

    model_config = {"from_attributes": True}
