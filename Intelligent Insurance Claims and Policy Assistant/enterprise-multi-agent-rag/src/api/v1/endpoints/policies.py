"""Policies endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user, require_perm
from src.api.schemas.policy_schema import PolicyCreateRequest, PolicyResponse
from src.database.repositories.policy_repository import PolicyRepository
from src.database.session import get_db
from src.services.policy_service import PolicyService

router = APIRouter(prefix="/policies", tags=["policies"])


@router.post("", response_model=PolicyResponse)
def create_policy(
    body: PolicyCreateRequest,
    user: CurrentUser = Depends(require_perm("policy:write_tenant")),
    db: Session = Depends(get_db),
):
    return PolicyRepository(db).create_policy(
        tenant_id=user.tenant_id,
        owner_user_id=body.owner_user_id,
        policy_number=body.policy_number,
        policy_type=body.policy_type,
        insurer_name=body.insurer_name,
        effective_date=body.effective_date,
        expiry_date=body.expiry_date,
        coverage_limit=body.coverage_limit,
        deductible=body.deductible,
        co_pay=body.co_pay,
        coinsurance_rate=body.coinsurance_rate,
        waiting_period_days=body.waiting_period_days,
        reporting_deadline_days=body.reporting_deadline_days,
    )


@router.get("", response_model=list[PolicyResponse])
def list_policies(
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return PolicyService().list_for_user(db, user.tenant_id, user.id, user.role)


@router.get("/{policy_id}", response_model=PolicyResponse)
def get_policy(
    policy_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return PolicyService().get_for_user(db, user.tenant_id, user.id, user.role, policy_id)
