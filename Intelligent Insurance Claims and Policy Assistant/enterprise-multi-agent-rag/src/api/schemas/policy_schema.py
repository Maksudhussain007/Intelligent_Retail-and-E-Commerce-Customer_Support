from datetime import date
from pydantic import BaseModel


class PolicyCreateRequest(BaseModel):
    policy_number: str
    policy_type: str
    insurer_name: str
    effective_date: date
    expiry_date: date
    coverage_limit: float
    deductible: float = 0.0
    co_pay: float = 0.0
    coinsurance_rate: float = 0.0
    waiting_period_days: int = 0
    reporting_deadline_days: int = 30
    owner_user_id: str | None = None


class PolicyResponse(BaseModel):
    id: str
    policy_number: str
    policy_type: str
    insurer_name: str
    status: str
    effective_date: date
    expiry_date: date
    coverage_limit: float
    deductible: float
    co_pay: float
    owner_user_id: str | None = None

    model_config = {"from_attributes": True}
