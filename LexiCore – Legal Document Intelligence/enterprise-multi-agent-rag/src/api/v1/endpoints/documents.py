import io, uuid
from fastapi import APIRouter,Depends,UploadFile,File,HTTPException,Form
from sqlalchemy.orm import Session
from pypdf import PdfReader
from docx import Document as DocxDocument
from src.core.config import get_settings
from src.core.database import get_db
from src.models.entities import Document,User,Matter
from src.security.auth import current_user
from src.chunking.clause_chunker import chunk_legal_text
from src.security.matter_access import user_can_access_matter
from src.security.audit_logger import record_event
from sqlalchemy import or_, and_
router=APIRouter(prefix="/documents",tags=["documents"])
def extract(name:str,data:bytes)->str:
    ext=name.lower().rsplit(".",1)[-1]
    if ext=="txt": return data.decode("utf-8-sig")
    if ext=="pdf": return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(data)).pages)
    if ext=="docx": return "\n".join(p.text for p in DocxDocument(io.BytesIO(data)).paragraphs)
    raise HTTPException(415,"Supported formats: PDF, DOCX, TXT")
@router.post("/upload")
async def upload(file:UploadFile=File(...),matter_id:str|None=Form(None),db:Session=Depends(get_db),user:User=Depends(current_user)):
    data=await file.read()
    if len(data)>get_settings().max_upload_mb*1024*1024: raise HTTPException(413,"File exceeds upload limit")
    if not matter_id or not user_can_access_matter(db,user,matter_id): raise HTTPException(404,"Matter not found or access denied")
    text=extract(file.filename or "upload.txt",data)
    if not text.strip(): raise HTTPException(422,"No extractable text found. Scanned PDFs require OCR before ingestion.")
    doc=Document(tenant_id=user.tenant_id,matter_id=matter_id,uploaded_by=user.id,name=(file.filename or "document")[:255],extracted_text=text,status="extracted")
    db.add(doc); db.commit(); db.refresh(doc)
    record_event(db,user.tenant_id,user.id,"document.uploaded","document",doc.id,{"matter_id":matter_id,"filename":doc.name})
    chunks=chunk_legal_text(text)
    return {"document_id":doc.id,"name":doc.name,"status":"extracted","characters":len(text),"chunk_count":len(chunks),"chunks":[{"index":c.chunk_index,"clause_number":c.clause_number,"heading_path":c.heading_path,"preview":c.text[:240]} for c in chunks]}
@router.get("")
def list_documents(db:Session=Depends(get_db),user:User=Depends(current_user)):
    rows=db.query(Document).filter_by(tenant_id=user.tenant_id).all()
    return [{"id":d.id,"name":d.name,"document_type":d.document_type,"status":d.status,"matter_id":d.matter_id,"created_at":d.created_at.isoformat()} for d in rows if (d.matter_id and user_can_access_matter(db,user,d.matter_id)) or (d.matter_id is None and d.uploaded_by==user.id)]
