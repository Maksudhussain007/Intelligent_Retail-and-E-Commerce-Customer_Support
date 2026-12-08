"""Human reviewer decision endpoint with tenant-scoped review records."""
from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel,Field
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import User
from src.models.legal_entities import AttorneyReview
from src.models.entities import Matter
from src.security.auth import current_user
from src.security.matter_access import user_can_access_matter
from src.security.audit_logger import record_event
router=APIRouter(prefix="/legal-review",tags=["legal-review"])
class Decision(BaseModel): action:str=Field(pattern="^(accept|modify|reject|request_more_info)$"); rationale:str=Field(min_length=3,max_length=5000)

class ReviewCreate(BaseModel): matter_id:str; finding_id:str|None=None; rationale:str=Field(default="AI extraction completed; reviewer assessment requested.",max_length=5000)
@router.get("")
def list_reviews(db:Session=Depends(get_db),user:User=Depends(current_user)):
    if user.role not in {"legal_reviewer","admin"}:raise HTTPException(403,"Legal reviewer role required")
    rows=db.query(AttorneyReview).filter_by(tenant_id=user.tenant_id,reviewer_id=user.id).order_by(AttorneyReview.created_at.desc()).all()
    return [{"id":r.id,"matter_id":r.matter_id,"decision":r.decision,"rationale":r.rationale,"created_at":r.created_at.isoformat()} for r in rows if user_can_access_matter(db,user,r.matter_id)]
@router.post("")
def create_review(body:ReviewCreate,db:Session=Depends(get_db),user:User=Depends(current_user)):
    if user.role not in {"legal_reviewer","admin"}:raise HTTPException(403,"Legal reviewer role required")
    if not user_can_access_matter(db,user,body.matter_id):raise HTTPException(404,"Matter not found or access denied")
    row=AttorneyReview(tenant_id=user.tenant_id,matter_id=body.matter_id,finding_id=body.finding_id,reviewer_id=user.id,decision="pending",rationale=body.rationale)
    db.add(row);db.commit();db.refresh(row)
    return {"id":row.id,"matter_id":row.matter_id,"decision":row.decision}

@router.post("/{review_id}/decision")
def decide(review_id:str,body:Decision,db:Session=Depends(get_db),user:User=Depends(current_user)):
    row=db.query(AttorneyReview).filter_by(id=review_id,tenant_id=user.tenant_id).first()
    if not row or not user_can_access_matter(db,user,row.matter_id):raise HTTPException(404,"Review not found")
    if user.role not in {"legal_reviewer","admin"}:raise HTTPException(403,"Legal reviewer role required")
    row.decision=body.action;row.rationale=body.rationale;row.reviewer_id=user.id;db.commit()
    record_event(db,user.tenant_id,user.id,"legal_review.decision_recorded","attorney_review",row.id,{"decision":body.action})
    return {"review_id":row.id,"decision":row.decision,"reviewer_id":row.reviewer_id,"recorded":True}
