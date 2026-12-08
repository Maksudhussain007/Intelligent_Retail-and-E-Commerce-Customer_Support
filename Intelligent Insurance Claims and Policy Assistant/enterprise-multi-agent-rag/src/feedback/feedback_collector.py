"""Feedback collector, analyzer, failed query analyzer, human review queue, and improvement manager."""

from sqlalchemy.orm import Session

from src.database.models.claim import Claim
from src.database.repositories.feedback_repository import FeedbackRepository


class FeedbackCollector:
    def collect(self, db: Session, tenant_id: str, user_id: str, rating: int, comment: str | None = None, message_id: str | None = None, claim_id: str | None = None):
        return FeedbackRepository(db).create_feedback(
            tenant_id=tenant_id,
            user_id=user_id,
            rating=rating,
            comment=comment,
            message_id=message_id,
            claim_id=claim_id,
        )


class FeedbackAnalyzer:
    def summarize(self, db: Session, tenant_id: str) -> dict:
        items = FeedbackRepository(db).list_by_tenant(tenant_id)
        avg = round(sum(i.rating for i in items) / max(1, len(items)), 2)
        return {"count": len(items), "average_rating": avg}


class FailedQueryAnalyzer:
    def low_confidence_executions(self, db: Session, tenant_id: str, threshold: float = 0.65):
        from src.database.repositories.agent_repository import AgentRepository

        return [e for e in AgentRepository(db).list_recent(tenant_id) if (e.confidence_score or 0.0) < threshold]


class HumanReviewQueue:
    def list_pending(self, db: Session, tenant_id: str):
        return (
            db.query(Claim)
            .filter(Claim.tenant_id == tenant_id, Claim.requires_human_review.is_(True))
            .order_by(Claim.created_at.desc())
            .all()
        )


class ImprovementManager:
    pass
