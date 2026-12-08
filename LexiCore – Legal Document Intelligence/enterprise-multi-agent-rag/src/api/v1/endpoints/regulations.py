"""Tenant-scoped regulation catalogue; regulatory sources must be version-verified."""
from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import User
from src.models.legal_entities import Regulation
from src.security.auth import current_user
router=APIRouter(prefix="/regulations",tags=["regulations"])
@router.get("")
def list_regulations(db:Session=Depends(get_db),user:User=Depends(current_user)):
    rows=db.query(Regulation).filter_by(tenant_id=user.tenant_id).all()
    return [{"id":r.id,"title":r.title,"jurisdiction":r.jurisdiction,"version_date":r.version_date,"status":r.status} for r in rows]
