"""Database-backed audit logger for sensitive security and claim actions."""

from typing import Any
from sqlalchemy.orm import Session

from src.database.models.audit_log import AuditLog


class AuditLogger:
    def __init__(self, db: Session) -> None:
        self.db = db

    def log(
        self,
        tenant_id: str,
        action: str,
        resource_type: str,
        resource_id: str | None = None,
        actor_user_id: str | None = None,
        ip_address: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> AuditLog:
        entry = AuditLog(
            tenant_id=tenant_id,
            actor_user_id=actor_user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            ip_address=ip_address,
            details_json=details or {},
        )
        self.db.add(entry)
        self.db.commit()
        self.db.refresh(entry)
        return entry
