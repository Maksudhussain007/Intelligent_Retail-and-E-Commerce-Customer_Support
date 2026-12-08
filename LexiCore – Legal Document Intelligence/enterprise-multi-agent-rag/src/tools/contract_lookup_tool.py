"""Tenant-scoped contract lookup tool."""
from sqlalchemy.orm import Session
from src.models.legal_entities import Contract

def lookup_contract(db: Session, tenant_id: str, contract_id: str) -> dict | None:
    row=db.query(Contract).filter_by(id=contract_id,tenant_id=tenant_id).first()
    return None if row is None else {"id":row.id,"title":row.title,"matter_id":row.matter_id,"version":row.version}
