"""Start and inspect document indexing jobs."""
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import Document,User
from src.security.auth import current_user
from src.security.matter_access import user_can_access_matter
from src.services.indexing_service import index_document
router=APIRouter(prefix="/ingestion",tags=["ingestion"])
@router.post("/{document_id}/start")
def start_ingestion(document_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    doc=db.query(Document).filter_by(id=document_id,tenant_id=user.tenant_id).first()
    if not doc or not doc.matter_id or not user_can_access_matter(db,user,doc.matter_id):raise HTTPException(404,"Document not found")
    try:return index_document(db,doc,user)
    except (ValueError,PermissionError) as exc:raise HTTPException(422,str(exc))
    except Exception as exc:
        doc.status="index_failed";db.add(doc);db.commit()
        raise HTTPException(503,f"Indexing service unavailable: {type(exc).__name__}")
@router.get("/{document_id}/status")
def ingestion_status(document_id:str,db:Session=Depends(get_db),user:User=Depends(current_user)):
    doc=db.query(Document).filter_by(id=document_id,tenant_id=user.tenant_id).first()
    if not doc or not doc.matter_id or not user_can_access_matter(db,user,doc.matter_id):raise HTTPException(404,"Document not found")
    return {"document_id":doc.id,"status":doc.status}
