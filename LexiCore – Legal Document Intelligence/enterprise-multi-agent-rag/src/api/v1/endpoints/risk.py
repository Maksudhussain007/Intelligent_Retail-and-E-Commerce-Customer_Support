"""Risk assessment history endpoint; deterministic scores are stored separately from model prose."""
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import User
from src.models.legal_entities import Contract,RiskAssessment
from src.security.auth import current_user
from src.security.matter_access import user_can_access_matter
router=APIRouter(prefix="/risk",tags=["risk"])
@router.get("/contracts/{contract_id}")
def contract_risk(contract_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    contract=db.query(Contract).filter_by(id=contract_id,tenant_id=user.tenant_id).first()
    if not contract or not user_can_access_matter(db,user,contract.matter_id):raise HTTPException(404,"Contract not found")
    rows=db.query(RiskAssessment).filter_by(contract_id=contract_id,tenant_id=user.tenant_id).order_by(RiskAssessment.id.desc()).all()
    return [{"id":r.id,"score":r.score,"rating":r.rating,"findings":r.findings,"requires_review":r.requires_review} for r in rows]
