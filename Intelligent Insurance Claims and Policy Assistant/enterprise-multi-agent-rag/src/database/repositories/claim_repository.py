"""Claim repository for claims, documents, checklists, coverage analyses, and eligibility."""

from sqlalchemy.orm import Session

from src.database.models.claim import Claim
from src.database.models.claim_checklist_item import ClaimChecklistItem
from src.database.models.claim_document import ClaimDocument
from src.database.models.coverage_analysis import CoverageAnalysis
from src.database.models.eligibility_check import EligibilityCheck


class ClaimRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_claim(self, **kwargs) -> Claim:
        claim = Claim(**kwargs)
        self.db.add(claim)
        self.db.commit()
        self.db.refresh(claim)
        return claim

    def get_by_id(self, claim_id: str, tenant_id: str) -> Claim | None:
        return (
            self.db.query(Claim)
            .filter(Claim.id == claim_id, Claim.tenant_id == tenant_id)
            .first()
        )

    def list_claims(
        self,
        tenant_id: str,
        claimant_user_id: str | None = None,
        status: str | None = None,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Claim]:
        q = self.db.query(Claim).filter(Claim.tenant_id == tenant_id)
        if claimant_user_id is not None:
            q = q.filter(Claim.claimant_user_id == claimant_user_id)
        if status is not None:
            q = q.filter(Claim.status == status)
        return q.order_by(Claim.created_at.desc()).offset(skip).limit(limit).all()

    def attach_document(self, **kwargs) -> ClaimDocument:
        cd = ClaimDocument(**kwargs)
        self.db.add(cd)
        self.db.commit()
        self.db.refresh(cd)
        return cd

    def upsert_checklist_items(
        self, claim_id: str, tenant_id: str, items: list[dict]
    ) -> list[ClaimChecklistItem]:
        self.db.query(ClaimChecklistItem).filter(
            ClaimChecklistItem.claim_id == claim_id,
            ClaimChecklistItem.tenant_id == tenant_id,
        ).delete()
        records = [
            ClaimChecklistItem(claim_id=claim_id, tenant_id=tenant_id, **item) for item in items
        ]
        self.db.add_all(records)
        self.db.commit()
        return records

    def save_coverage_analysis(self, **kwargs) -> CoverageAnalysis:
        analysis = CoverageAnalysis(**kwargs)
        self.db.add(analysis)
        self.db.commit()
        self.db.refresh(analysis)
        return analysis

    def save_eligibility_check(self, **kwargs) -> EligibilityCheck:
        check = EligibilityCheck(**kwargs)
        self.db.add(check)
        self.db.commit()
        self.db.refresh(check)
        return check

    def update_claim_status(
        self,
        claim_id: str,
        tenant_id: str,
        status: str,
        recommended_payout: float | None = None,
        requires_human_review: bool | None = None,
        escalation_reason: str | None = None,
    ) -> Claim | None:
        claim = self.get_by_id(claim_id, tenant_id)
        if not claim:
            return None
        claim.status = status
        if recommended_payout is not None:
            claim.recommended_payout = recommended_payout
        if requires_human_review is not None:
            claim.requires_human_review = requires_human_review
        if escalation_reason is not None:
            claim.escalation_reason = escalation_reason
        self.db.commit()
        self.db.refresh(claim)
        return claim
