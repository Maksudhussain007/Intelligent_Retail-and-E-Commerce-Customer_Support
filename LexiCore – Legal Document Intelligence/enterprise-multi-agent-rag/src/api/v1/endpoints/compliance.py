"""Preliminary compliance assessment API; never represents a binding determination."""
from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel,Field
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import User,Matter
from src.models.legal_entities import ComplianceAssessment,Regulation
from src.security.auth import current_user
from src.security.matter_access import user_can_access_matter
router=APIRouter(prefix="/compliance",tags=["compliance"])
class AssessmentRequest(BaseModel): matter_id:str; regulation_ids:list[str]=Field(min_length=1)
@router.post("/assess")
def assess(body:AssessmentRequest,db:Session=Depends(get_db),user:User=Depends(current_user)):
    if user.role not in {"compliance_officer","admin"}:raise HTTPException(403,"Compliance officer role required")
    if not user_can_access_matter(db,user,body.matter_id):raise HTTPException(404,"Matter not found or access denied")
    regs=db.query(Regulation).filter(Regulation.tenant_id==user.tenant_id,Regulation.id.in_(body.regulation_ids)).all()
    if len(regs)!=len(set(body.regulation_ids)):raise HTTPException(404,"One or more regulations not found in this tenant")
    row=ComplianceAssessment(tenant_id=user.tenant_id,matter_id=body.matter_id,status="needs_human_review",summary="Assessment queued for evidence mapping and qualified compliance review.")
    db.add(row);db.commit();db.refresh(row)
    return {"assessment_id":row.id,"status":"Needs human review","regulation_ids":body.regulation_ids,"message":"No compliance verdict is inferred without mapped contract/policy evidence and a reviewer."}
