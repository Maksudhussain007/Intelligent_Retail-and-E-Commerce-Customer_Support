"""Policy and Claim services + Adjuster Review service."""

import uuid
from datetime import date
from typing import Any
from sqlalchemy.orm import Session

from src.core.constants import ClaimStatus, UserRole
from src.core.exceptions import ResourceNotFoundError
from src.database.repositories.adjuster_repository import AdjusterRepository
from src.database.repositories.claim_repository import ClaimRepository
from src.database.repositories.policy_repository import PolicyRepository
from src.domain.insurance.schemas import EligibilityCheckInput
from src.orchestration.workflows.claims_workflow import ClaimsWorkflow
from src.security.audit_logger import AuditLogger
from src.security.authorization import authorize_claim_access, authorize_policy_access


class PolicyService:
    def list_for_user(self, db: Session, tenant_id: str, user_id: str, role: str):
        repo = PolicyRepository(db)
        owner = user_id if role == UserRole.CUSTOMER.value else None
        return repo.list_policies(tenant_id=tenant_id, owner_user_id=owner)

    def get_for_user(self, db: Session, tenant_id: str, user_id: str, role: str, policy_id: str):
        policy = PolicyRepository(db).get_by_id(policy_id, tenant_id)
        if not policy:
            raise ResourceNotFoundError("Policy not found.")
        authorize_policy_access(user_id, role, tenant_id, policy.tenant_id, policy.owner_user_id)
        return policy


class ClaimService:
    def __init__(self, store=None, embedder=None) -> None:
        self.workflow = ClaimsWorkflow(store=store, embedder=embedder)

    def create_claim(
        self,
        db: Session,
        tenant_id: str,
        user_id: str,
        role: str,
        policy_id: str,
        claim_type: str,
        incident_date: date,
        reported_date: date,
        incident_description: str,
        claimed_amount: float,
    ):
        policy = PolicyRepository(db).get_by_id(policy_id, tenant_id)
        if not policy:
            raise ResourceNotFoundError("Policy not found.")
        authorize_policy_access(user_id, role, tenant_id, policy.tenant_id, policy.owner_user_id)

        claim = ClaimRepository(db).create_claim(
            tenant_id=tenant_id,
            policy_id=policy_id,
            claimant_user_id=user_id,
            claim_number=f"CLM-{uuid.uuid4().hex[:8].upper()}",
            claim_type=claim_type,
            incident_date=incident_date,
            reported_date=reported_date,
            incident_description=incident_description,
            claimed_amount=claimed_amount,
            status=ClaimStatus.SUBMITTED.value,
        )
        AuditLogger(db).log(tenant_id, "claim_created", "claim", claim.id, actor_user_id=user_id)
        return claim

    def analyze_claim(self, db: Session, tenant_id: str, user_id: str, role: str, claim_id: str) -> dict[str, Any]:
        c_repo = ClaimRepository(db)
        claim = c_repo.get_by_id(claim_id, tenant_id)
        if not claim:
            raise ResourceNotFoundError("Claim not found.")
        authorize_claim_access(user_id, role, tenant_id, claim.tenant_id, claim.claimant_user_id)

        policy = PolicyRepository(db).get_by_id(claim.policy_id, tenant_id)
        if not policy:
            raise ResourceNotFoundError("Associated policy not found.")

        submitted_cats = [cd.document_category for cd in claim.claim_documents]
        named = [p.full_name for p in policy.insured_parties]
        claimant_name = named[0] if named else "Policyholder"

        elig_in = EligibilityCheckInput(
            policy_status=policy.status,
            effective_date=policy.effective_date,
            expiry_date=policy.expiry_date,
            incident_date=claim.incident_date,
            reported_date=claim.reported_date,
            waiting_period_days=policy.waiting_period_days,
            reporting_deadline_days=policy.reporting_deadline_days,
            claimed_amount=claim.claimed_amount,
            coverage_limit=policy.coverage_limit,
            deductible=policy.deductible,
            co_pay=policy.co_pay,
            coinsurance_rate=policy.coinsurance_rate,
            claimant_name=claimant_name,
            named_insureds=named,
        )

        result = self.workflow.run(
            tenant_id=tenant_id,
            policy_id=policy.id,
            claim_type=claim.claim_type,
            incident_description=claim.incident_description,
            submitted_categories=submitted_cats,
            eligibility_input=elig_in,
        )

        c_repo.upsert_checklist_items(
            claim.id,
            tenant_id,
            [
                {
                    "document_category": it["document_category"],
                    "is_required": it["is_required"],
                    "is_present": it["is_present"],
                    "status": it["status"],
                    "details": it.get("details"),
                }
                for it in result["checklist"]["items"]
            ],
        )

        cov = result["coverage_analysis"]
        c_repo.save_coverage_analysis(
            tenant_id=tenant_id,
            claim_id=claim.id,
            policy_id=policy.id,
            verdict=cov["verdict"],
            confidence_score=cov["confidence_score"],
            applicable_coverages=cov["applicable_coverages"],
            applicable_exclusions=cov["applicable_exclusions"],
            applicable_endorsements=cov["applicable_endorsements"],
            conditions=cov["conditions"],
            missing_information=cov["missing_information"],
            citations=cov["citations"],
            summary=cov["summary"],
        )

        el = result["eligibility"]
        payout = el["payout"]
        c_repo.save_eligibility_check(
            tenant_id=tenant_id,
            claim_id=claim.id,
            policy_id=policy.id,
            is_eligible=el["is_eligible"],
            policy_active_on_loss_date=el["policy_active_on_loss_date"],
            within_waiting_period=el["within_waiting_period"],
            within_reporting_deadline=el["within_reporting_deadline"],
            within_coverage_limit=el["within_coverage_limit"],
            insured_party_verified=el["insured_party_verified"],
            required_documents_complete=el["required_documents_complete"],
            estimated_payout=payout["estimated_payout"],
            deductible_applied=payout["deductible_applied"],
            co_pay_applied=payout["co_pay_applied"],
            reasons=el["reasons"],
        )

        new_status = ClaimStatus.ESCALATED.value if result["requires_human_review"] else ClaimStatus.UNDER_REVIEW.value
        c_repo.update_claim_status(
            claim.id,
            tenant_id,
            status=new_status,
            recommended_payout=payout["estimated_payout"],
            requires_human_review=result["requires_human_review"],
            escalation_reason=result.get("escalation_reason"),
        )
        AuditLogger(db).log(tenant_id, "claim_analyzed", "claim", claim.id, actor_user_id=user_id)
        return result


class AdjusterReviewService:
    def record_decision(
        self,
        db: Session,
        tenant_id: str,
        adjuster_user_id: str,
        claim_id: str,
        decision: str,
        rationale: str,
        approved_amount: float | None = None,
        overrode_ai: bool = False,
    ):
        c_repo = ClaimRepository(db)
        claim = c_repo.get_by_id(claim_id, tenant_id)
        if not claim:
            raise ResourceNotFoundError("Claim not found.")

        dec_rec = AdjusterRepository(db).create_decision(
            tenant_id=tenant_id,
            claim_id=claim_id,
            adjuster_user_id=adjuster_user_id,
            decision=decision,
            approved_amount=approved_amount,
            overrode_ai_recommendation=overrode_ai,
            rationale=rationale,
        )

        status_map = {
            "approve": ClaimStatus.APPROVED.value,
            "modify": ClaimStatus.PARTIALLY_APPROVED.value,
            "reject": ClaimStatus.REJECTED.value,
            "request_info": ClaimStatus.NEEDS_INFO.value,
        }
        new_status = status_map.get(decision.lower(), ClaimStatus.UNDER_REVIEW.value)
        c_repo.update_claim_status(claim_id, tenant_id, status=new_status, recommended_payout=approved_amount)
        AuditLogger(db).log(
            tenant_id=tenant_id,
            actor_user_id=adjuster_user_id,
            action="adjuster_decision",
            resource_type="claim",
            resource_id=claim_id,
            details={"decision": decision, "approved_amount": approved_amount, "overrode_ai": overrode_ai},
        )
        return dec_rec
