"""AdjusterDecision repository."""

from sqlalchemy.orm import Session

from src.database.models.adjuster_decision import AdjusterDecision


class AdjusterRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_decision(self, **kwargs) -> AdjusterDecision:
        dec = AdjusterDecision(**kwargs)
        self.db.add(dec)
        self.db.commit()
        self.db.refresh(dec)
        return dec

    def list_by_claim(self, claim_id: str, tenant_id: str) -> list[AdjusterDecision]:
        return (
            self.db.query(AdjusterDecision)
            .filter(AdjusterDecision.claim_id == claim_id, AdjusterDecision.tenant_id == tenant_id)
            .order_by(AdjusterDecision.created_at.desc())
            .all()
        )
