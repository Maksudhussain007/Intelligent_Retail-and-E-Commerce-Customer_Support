"""AgentExecution repository."""

from datetime import datetime, timezone
from sqlalchemy.orm import Session

from src.database.models.agent_execution import AgentExecution


class AgentRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_execution(self, **kwargs) -> AgentExecution:
        execution = AgentExecution(**kwargs)
        self.db.add(execution)
        self.db.commit()
        self.db.refresh(execution)
        return execution

    def get_by_id(self, execution_id: str, tenant_id: str) -> AgentExecution | None:
        return (
            self.db.query(AgentExecution)
            .filter(AgentExecution.id == execution_id, AgentExecution.tenant_id == tenant_id)
            .first()
        )

    def complete_execution(
        self,
        execution_id: str,
        tenant_id: str,
        status: str,
        steps_trace: list,
        citations: list,
        confidence_score: float | None,
        escalated_to_human: bool = False,
        escalation_reason: str | None = None,
        total_tokens: int = 0,
        estimated_cost_usd: float = 0.0,
        latency_ms: float = 0.0,
    ) -> AgentExecution | None:
        execution = self.get_by_id(execution_id, tenant_id)
        if not execution:
            return None
        execution.status = status
        execution.steps_trace = steps_trace
        execution.citations_json = citations
        execution.confidence_score = confidence_score
        execution.escalated_to_human = escalated_to_human
        execution.escalation_reason = escalation_reason
        execution.total_tokens = total_tokens
        execution.estimated_cost_usd = estimated_cost_usd
        execution.latency_ms = latency_ms
        execution.completed_at = datetime.now(timezone.utc)
        self.db.commit()
        self.db.refresh(execution)
        return execution

    def list_recent(self, tenant_id: str, limit: int = 50) -> list[AgentExecution]:
        return (
            self.db.query(AgentExecution)
            .filter(AgentExecution.tenant_id == tenant_id)
            .order_by(AgentExecution.created_at.desc())
            .limit(limit)
            .all()
        )
