"""Append-only audit event writer for sensitive legal workflow actions."""
from sqlalchemy.orm import Session
from src.models.legal_entities import AuditLog

def record_event(db:Session,tenant_id:str,actor_id:str|None,action:str,entity_type:str,entity_id:str|None=None,details:dict|None=None)->AuditLog:
    if not tenant_id or not action or not entity_type:raise ValueError("tenant, action and entity type are required")
    row=AuditLog(tenant_id=tenant_id,actor_id=actor_id,action=action,entity_type=entity_type,entity_id=entity_id,details=details or {})
    db.add(row);db.commit();db.refresh(row);return row
