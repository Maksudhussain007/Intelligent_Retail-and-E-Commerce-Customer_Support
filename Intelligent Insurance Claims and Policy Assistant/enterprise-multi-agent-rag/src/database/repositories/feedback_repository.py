"""Feedback repository."""

from sqlalchemy.orm import Session

from src.database.models.feedback import Feedback


class FeedbackRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_feedback(self, **kwargs) -> Feedback:
        fb = Feedback(**kwargs)
        self.db.add(fb)
        self.db.commit()
        self.db.refresh(fb)
        return fb

    def list_by_tenant(self, tenant_id: str, limit: int = 100) -> list[Feedback]:
        return (
            self.db.query(Feedback)
            .filter(Feedback.tenant_id == tenant_id)
            .order_by(Feedback.created_at.desc())
            .limit(limit)
            .all()
        )
