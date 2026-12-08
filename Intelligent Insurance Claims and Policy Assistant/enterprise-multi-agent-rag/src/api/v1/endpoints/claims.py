"""Claims endpoints: create, list, detail, attach document, analyze, adjuster decision."""

from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user, require_perm
from src.api.schemas.claim_schema import AdjusterDecisionRequest, ClaimCreateRequest, ClaimResponse
from src.core.constants import UserRole
from src.core.exceptions import ResourceNotFoundError
from src.database.repositories.adjuster_repository import AdjusterRepository
from src.database.repositories.claim_repository import ClaimRepository
from src.database.session import get_db
from src.security.authorization import authorize_claim_access
from src.services.claim_service import AdjusterReviewService, ClaimService

router = APIRouter(prefix="/claims", tags=["claims"])


@router.post("", response_model=ClaimResponse)
def create_claim(
    body: ClaimCreateRequest,
    user: CurrentUser = Depends(require_perm("claim:create")),
    db: Session = Depends(get_db),
):
    return ClaimService().create_claim(
        db=db,
        tenant_id=user.tenant_id,
        user_id=user.id,
        role=user.role,
        policy_id=body.policy_id,
        claim_type=body.claim_type,
        incident_date=body.incident_date,
        reported_date=body.reported_date,
        incident_description=body.incident_description,
        claimed_amount=body.claimed_amount,
    )


@router.get("", response_model=list[ClaimResponse])
def list_claims(
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    claimant = user.id if user.role == UserRole.CUSTOMER.value else None
    return ClaimRepository(db).list_claims(user.tenant_id, claimant_user_id=claimant)


@router.get("/{claim_id}")
def get_claim(
    claim_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    claim = ClaimRepository(db).get_by_id(claim_id, user.tenant_id)
    if not claim:
        raise ResourceNotFoundError("Claim not found.")
    authorize_claim_access(user.id, user.role, user.tenant_id, claim.tenant_id, claim.claimant_user_id)
    decisions = AdjusterRepository(db).list_by_claim(claim.id, user.tenant_id)
    return {
        "claim": ClaimResponse.model_validate(claim),
        "checklist": [
            {
                "document_category": i.document_category,
                "is_required": i.is_required,
                "is_present": i.is_present,
                "status": i.status,
                "details": i.details,
            }
            for i in claim.checklist_items
        ],
        "coverage_analyses": [
            {
                "verdict": c.verdict,
                "confidence_score": c.confidence_score,
                "applicable_coverages": c.applicable_coverages,
                "applicable_exclusions": c.applicable_exclusions,
                "applicable_endorsements": c.applicable_endorsements,
                "citations": c.citations,
                "summary": c.summary,
            }
            for c in claim.coverage_analyses
        ],
        "eligibility_checks": [
            {
                "is_eligible": e.is_eligible,
                "policy_active_on_loss_date": e.policy_active_on_loss_date,
                "within_waiting_period": e.within_waiting_period,
                "within_reporting_deadline": e.within_reporting_deadline,
                "within_coverage_limit": e.within_coverage_limit,
                "insured_party_verified": e.insured_party_verified,
                "required_documents_complete": e.required_documents_complete,
                "estimated_payout": e.estimated_payout,
                "deductible_applied": e.deductible_applied,
                "reasons": e.reasons,
            }
            for e in claim.eligibility_checks
        ],
        "adjuster_decisions": [
            {
                "decision": d.decision,
                "approved_amount": d.approved_amount,
                "overrode_ai_recommendation": d.overrode_ai_recommendation,
                "rationale": d.rationale,
                "created_at": d.created_at,
            }
            for d in decisions
        ],
    }


@router.post("/{claim_id}/documents")
def attach_claim_document(
    claim_id: str,
    document_id: str = Form(...),
    document_category: str = Form(...),
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    repo = ClaimRepository(db)
    claim = repo.get_by_id(claim_id, user.tenant_id)
    if not claim:
        raise ResourceNotFoundError("Claim not found.")
    authorize_claim_access(user.id, user.role, user.tenant_id, claim.tenant_id, claim.claimant_user_id)
    cd = repo.attach_document(
        tenant_id=user.tenant_id,
        claim_id=claim_id,
        document_id=document_id,
        document_category=document_category,
    )
    return {"id": cd.id, "claim_id": claim_id, "document_id": document_id, "document_category": document_category}


@router.post("/{claim_id}/analyze")
def analyze_claim(
    claim_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return ClaimService().analyze_claim(db, user.tenant_id, user.id, user.role, claim_id)


@router.post("/{claim_id}/decision")
def decide_claim(
    claim_id: str,
    body: AdjusterDecisionRequest,
    user: CurrentUser = Depends(require_perm("claim:decide")),
    db: Session = Depends(get_db),
):
    dec = AdjusterReviewService().record_decision(
        db=db,
        tenant_id=user.tenant_id,
        adjuster_user_id=user.id,
        claim_id=claim_id,
        decision=body.decision,
        rationale=body.rationale,
        approved_amount=body.approved_amount,
        overrode_ai=body.overrode_ai_recommendation,
    )
    return {"id": dec.id, "claim_id": claim_id, "decision": dec.decision, "approved_amount": dec.approved_amount}
