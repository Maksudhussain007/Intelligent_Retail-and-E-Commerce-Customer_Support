"""Evaluation repository."""

from sqlalchemy.orm import Session

from src.database.models.evaluation import Evaluation


class EvaluationRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_evaluation(self, **kwargs) -> Evaluation:
        ev = Evaluation(**kwargs)
        self.db.add(ev)
        self.db.commit()
        self.db.refresh(ev)
        return ev

    def list_evaluations(self, tenant_id: str | None = None, limit: int = 50) -> list[Evaluation]:
        q = self.db.query(Evaluation)
        if tenant_id is not None:
            q = q.filter(Evaluation.tenant_id == tenant_id)
        return q.order_by(Evaluation.created_at.desc()).limit(limit).all()
