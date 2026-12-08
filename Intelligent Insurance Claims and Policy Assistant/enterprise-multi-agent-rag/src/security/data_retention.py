"""Data retention and deletion policy helpers (GDPR/HIPAA-aligned practices)."""

from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session

from src.database.models.audit_log import AuditLog
from src.database.models.conversation import Conversation


class DataRetentionService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def purge_expired_conversations(self, tenant_id: str, retention_days: int = 365) -> int:
        cutoff = datetime.now(timezone.utc) - timedelta(days=retention_days)
        convs = (
            self.db.query(Conversation)
            .filter(Conversation.tenant_id == tenant_id, Conversation.updated_at < cutoff)
            .all()
        )
        count = len(convs)
        for conv in convs:
            self.db.delete(conv)
        self.db.commit()
        return count

    def count_audit_logs_older_than(self, tenant_id: str, days: int = 2555) -> int:
        cutoff = datetime.now(timezone.utc) - timedelta(days=days)
        return (
            self.db.query(AuditLog)
            .filter(AuditLog.tenant_id == tenant_id, AuditLog.created_at < cutoff)
            .count()
        )
