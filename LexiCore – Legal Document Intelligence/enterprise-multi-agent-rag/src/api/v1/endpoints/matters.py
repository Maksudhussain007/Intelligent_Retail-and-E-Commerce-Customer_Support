from fastapi import APIRouter,Depends
from pydantic import BaseModel,Field
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import Matter,User
from src.security.auth import current_user
from src.security.matter_access import user_can_access_matter
router=APIRouter(prefix="/matters",tags=["matters"])
class MatterCreate(BaseModel): name:str=Field(min_length=2,max_length=250); description:str=""
@router.post("")
def create_matter(body:MatterCreate,db:Session=Depends(get_db),user:User=Depends(current_user)):
    matter=Matter(tenant_id=user.tenant_id,created_by=user.id,name=body.name,description=body.description); db.add(matter); db.commit(); db.refresh(matter)
    return {"id":matter.id,"name":matter.name,"description":matter.description}
@router.get("")
def list_matters(db:Session=Depends(get_db),user:User=Depends(current_user)):
    return [{"id":m.id,"name":m.name,"description":m.description} for m in db.query(Matter).filter_by(tenant_id=user.tenant_id).all() if user_can_access_matter(db,user,m.id)]
