"""Document, Indexing, Retrieval, Agent, Evaluation, Feedback, Analytics, Coverage, Eligibility, Notification services."""

from typing import Any
from sqlalchemy.orm import Session

from src.database.repositories.agent_repository import AgentRepository
from src.database.repositories.claim_repository import ClaimRepository
from src.database.repositories.document_repository import DocumentRepository
from src.database.repositories.evaluation_repository import EvaluationRepository
from src.database.repositories.feedback_repository import FeedbackRepository
from src.domain.insurance.coverage_analyzer import CoverageAnalyzer
from src.domain.insurance.eligibility_engine import EligibilityEngine


class DocumentService:
    def list_documents(self, db: Session, tenant_id: str, policy_id: str | None = None):
        return DocumentRepository(db).list_by_tenant(tenant_id=tenant_id, policy_id=policy_id)

    def get_document(self, db: Session, tenant_id: str, document_id: str):
        return DocumentRepository(db).get_by_id(document_id, tenant_id)


class IndexingService:
    def get_chunks(self, db: Session, tenant_id: str, document_id: str):
        return DocumentRepository(db).get_chunks_by_document(document_id, tenant_id)


class RetrievalService:
    def __init__(self, store=None, embedder=None) -> None:
        from src.agents.retrieval_agent.agent import RetrievalAgent

        self.agent = RetrievalAgent(store=store, embedder=embedder)

    def search(self, tenant_id: str, query: str, policy_id: str | None = None, top_k: int = 8) -> dict[str, Any]:
        return self.agent.execute({"tenant_id": tenant_id, "query": query, "policy_id": policy_id, "top_k": top_k}).output


class AgentService:
    def get_execution(self, db: Session, tenant_id: str, execution_id: str):
        return AgentRepository(db).get_by_id(execution_id, tenant_id)

    def list_recent(self, db: Session, tenant_id: str, limit: int = 50):
        return AgentRepository(db).list_recent(tenant_id, limit=limit)


class EvaluationService:
    def list_reports(self, db: Session, tenant_id: str | None = None):
        return EvaluationRepository(db).list_evaluations(tenant_id=tenant_id)


class FeedbackService:
    def submit(self, db: Session, tenant_id: str, user_id: str, rating: int, comment: str | None = None, message_id: str | None = None, claim_id: str | None = None):
        return FeedbackRepository(db).create_feedback(
            tenant_id=tenant_id,
            user_id=user_id,
            rating=rating,
            comment=comment,
            message_id=message_id,
            claim_id=claim_id,
        )


class AnalyticsService:
    def summary(self, db: Session, tenant_id: str) -> dict[str, Any]:
        execs = AgentRepository(db).list_recent(tenant_id, limit=200)
        claims = ClaimRepository(db).list_claims(tenant_id, limit=200)
        docs = DocumentRepository(db).list_by_tenant(tenant_id, limit=200)
        avg_conf = round(sum(e.confidence_score or 0.0 for e in execs) / max(1, len(execs)), 3)
        avg_lat = round(sum(e.latency_ms or 0.0 for e in execs) / max(1, len(execs)), 2)
        escalated = sum(1 for c in claims if c.requires_human_review)
        return {
            "total_queries": len(execs),
            "total_claims": len(claims),
            "escalated_claims": escalated,
            "total_documents": len(docs),
            "avg_confidence_score": avg_conf,
            "avg_latency_ms": avg_lat,
        }


class CoverageService(CoverageAnalyzer):
    pass


class EligibilityService(EligibilityEngine):
    pass


class NotificationService:
    def notify(self, recipient: str, subject: str, message: str) -> dict[str, str]:
        return {"recipient": recipient, "subject": subject, "status": "queued"}
