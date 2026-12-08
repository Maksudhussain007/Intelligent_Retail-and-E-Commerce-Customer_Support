from fastapi import APIRouter,Depends
from pydantic import BaseModel,Field
from src.models.entities import User
from src.security.auth import current_user
from src.orchestration.graph import run_rag
from src.core.database import get_db
from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.security.matter_access import user_can_access_matter
router=APIRouter(prefix="/chat",tags=["RAG chat"])
class ChatRequest(BaseModel): query:str=Field(min_length=3,max_length=8000); matter_id:str=Field(min_length=1)
@router.post("")
async def chat(body:ChatRequest,user:User=Depends(current_user),db:Session=Depends(get_db)):
    if not user_can_access_matter(db,user,body.matter_id): raise HTTPException(404,"Matter not found or access denied")
    return await run_rag(body.query,user.tenant_id,user.id,user.role,body.matter_id)
