"""Tenant-scoped regulatory source lookup."""
from sqlalchemy.orm import Session
from src.models.legal_entities import Regulation,RegulatoryRequirement

def lookup_regulation(db:Session,tenant_id:str,regulation_id:str)->dict|None:
    row=db.query(Regulation).filter_by(id=regulation_id,tenant_id=tenant_id).first()
    if row is None:return None
    requirements=db.query(RegulatoryRequirement).filter_by(regulation_id=row.id,tenant_id=tenant_id).all()
    return {"id":row.id,"title":row.title,"jurisdiction":row.jurisdiction,"version_date":row.version_date,"status":row.status,"requirements":[{"id":r.id,"reference":r.reference,"text":r.text} for r in requirements]}
