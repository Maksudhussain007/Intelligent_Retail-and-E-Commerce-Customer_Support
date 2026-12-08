"""Search clause text only inside a tenant and matter boundary."""
from sqlalchemy.orm import Session
from src.models.legal_entities import Clause

def search_clauses(db: Session, tenant_id: str, matter_id: str, query: str, limit: int=20) -> list[dict]:
    if not query.strip(): return []
    rows=db.query(Clause).filter_by(tenant_id=tenant_id,matter_id=matter_id).filter(Clause.text.ilike(f"%{query.strip()}%")).limit(min(max(limit,1),100)).all()
    return [{"id":r.id,"contract_id":r.contract_id,"clause_number":r.clause_number,"clause_type":r.clause_type,"text":r.text} for r in rows]
