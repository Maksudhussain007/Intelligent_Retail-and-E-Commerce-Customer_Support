"""Tenant-scoped contract APIs with evidence-preserving clause extraction."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import User, Matter, Document
from src.models.legal_entities import Contract, Clause, Obligation, RiskAssessment
from src.security.auth import current_user
from src.security.matter_access import user_can_access_matter
from src.security.audit_logger import record_event
from src.domain.legal.clause_extractor import extract_numbered_clauses
from src.domain.legal.clause_classifier import classify_clause
from src.domain.legal.obligation_extractor import extract_obligations

router=APIRouter(prefix="/contracts",tags=["contracts"])
class ContractCreate(BaseModel):
    matter_id:str
    title:str=Field(min_length=2,max_length=255)
    document_id:str|None=None
    contract_type:str="unknown"
    version:str="1"
    effective_date:str|None=None
    governing_law:str|None=None

@router.post("")
def create_contract(body:ContractCreate,db:Session=Depends(get_db),user:User=Depends(current_user)):
    if not user_can_access_matter(db,user,body.matter_id): raise HTTPException(404,"Matter not found or access denied")
    doc=None
    if body.document_id:
        doc=db.query(Document).filter_by(id=body.document_id,tenant_id=user.tenant_id,matter_id=body.matter_id).first()
        if not doc: raise HTTPException(404,"Document not found in this matter")
    row=Contract(tenant_id=user.tenant_id,matter_id=body.matter_id,document_id=body.document_id,title=body.title,contract_type=body.contract_type,version=body.version,effective_date=body.effective_date,governing_law=body.governing_law)
    db.add(row);db.commit();db.refresh(row)
    record_event(db,user.tenant_id,user.id,"contract.created","contract",row.id,{"matter_id":row.matter_id})
    return {"id":row.id,"title":row.title,"matter_id":row.matter_id,"version":row.version}

@router.get("")
def list_contracts(db:Session=Depends(get_db),user:User=Depends(current_user)):
    rows=db.query(Contract).filter_by(tenant_id=user.tenant_id).all()
    return [{"id":r.id,"title":r.title,"matter_id":r.matter_id,"version":r.version,"contract_type":r.contract_type} for r in rows if user_can_access_matter(db,user,r.matter_id)]

@router.get("/{contract_id}")
def get_contract(contract_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    row=db.query(Contract).filter_by(id=contract_id,tenant_id=user.tenant_id).first()
    if not row or not user_can_access_matter(db,user,row.matter_id): raise HTTPException(404,"Contract not found")
    return {"id":row.id,"title":row.title,"matter_id":row.matter_id,"version":row.version,"effective_date":row.effective_date,"governing_law":row.governing_law}

@router.get("/{contract_id}/clauses")
def list_clauses(contract_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    contract=db.query(Contract).filter_by(id=contract_id,tenant_id=user.tenant_id).first()
    if not contract or not user_can_access_matter(db,user,contract.matter_id): raise HTTPException(404,"Contract not found")
    return [{"id":c.id,"clause_number":c.clause_number,"clause_type":c.clause_type,"text":c.text,"page":c.page} for c in db.query(Clause).filter_by(contract_id=contract_id,tenant_id=user.tenant_id).all()]

@router.get("/{contract_id}/obligations")
def list_obligations(contract_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    contract=db.query(Contract).filter_by(id=contract_id,tenant_id=user.tenant_id).first()
    if not contract or not user_can_access_matter(db,user,contract.matter_id): raise HTTPException(404,"Contract not found")
    return [{"id":o.id,"description":o.description,"obligor":o.obligor,"deadline":o.deadline,"citation":o.citation} for o in db.query(Obligation).filter_by(contract_id=contract_id,tenant_id=user.tenant_id).all()]

@router.post("/{contract_id}/review")
def review_contract(contract_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    row=db.query(Contract).filter_by(id=contract_id,tenant_id=user.tenant_id).first()
    if not row or not user_can_access_matter(db,user,row.matter_id): raise HTTPException(404,"Contract not found")
    if not row.document_id: raise HTTPException(422,"Attach an extracted document before review")
    doc=db.query(Document).filter_by(id=row.document_id,tenant_id=user.tenant_id,matter_id=row.matter_id).first()
    if not doc: raise HTTPException(404,"Source document not found")
    clauses=extract_numbered_clauses(doc.extracted_text)
    db.query(Clause).filter_by(contract_id=row.id,tenant_id=user.tenant_id).delete()
    for c in clauses:
        kinds=classify_clause(c.text)
        db.add(Clause(tenant_id=user.tenant_id,matter_id=row.matter_id,contract_id=row.id,clause_number=c.number or "unclassified",clause_type=kinds[0] if kinds else "other",text=c.text))
    obligations=extract_obligations(doc.extracted_text)
    db.query(Obligation).filter_by(contract_id=row.id,tenant_id=user.tenant_id).delete()
    for text in obligations:
        db.add(Obligation(tenant_id=user.tenant_id,matter_id=row.matter_id,contract_id=row.id,description=text,citation={"document_id":doc.id,"version":row.version}))
    assessment=RiskAssessment(tenant_id=user.tenant_id,matter_id=row.matter_id,contract_id=row.id,score=0,rating="Insufficient information",findings=[],requires_review=True)
    db.add(assessment);db.commit()
    record_event(db,user.tenant_id,user.id,"contract.first_pass_reviewed","contract",row.id,{"clause_count":len(clauses),"obligation_candidates":len(obligations)})
    return {"contract_id":row.id,"clause_count":len(clauses),"obligation_candidates":len(obligations),"risk_rating":"Insufficient information","requires_human_review":True,"message":"Extraction completed. Risk conclusions require configured playbooks, evidence validation and legal reviewer approval."}
