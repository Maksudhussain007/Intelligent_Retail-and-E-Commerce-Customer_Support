"""Deterministic eligibility check endpoint."""

from fastapi import APIRouter, Depends

from src.api.dependencies import CurrentUser, get_current_user
from src.domain.insurance.eligibility_engine import EligibilityEngine
from src.domain.insurance.schemas import EligibilityCheckInput, EligibilityCheckResult

router = APIRouter(prefix="/eligibility", tags=["eligibility"])


@router.post("/verify", response_model=EligibilityCheckResult)
def verify_eligibility(
    body: EligibilityCheckInput,
    user: CurrentUser = Depends(get_current_user),
):
    return EligibilityEngine().verify(body)
