"""Database-backed matter authorization with tenant isolation and ethical walls."""
from sqlalchemy.orm import Session
from src.models.entities import Matter, User
from src.models.legal_entities import MatterMembership, MatterEthicalWall

def can_access_matter(*, user_tenant_id: str, matter_tenant_id: str, user_id: str, assigned_user_ids: set[str], ethical_wall_user_ids: set[str] | None = None) -> bool:
    if not user_tenant_id or user_tenant_id != matter_tenant_id: return False
    if user_id in (ethical_wall_user_ids or set()): return False
    return user_id in assigned_user_ids

def user_can_access_matter(db: Session, user: User, matter_id: str) -> bool:
    matter=db.query(Matter).filter_by(id=matter_id,tenant_id=user.tenant_id).first()
    if matter is None: return False
    if db.query(MatterEthicalWall).filter_by(tenant_id=user.tenant_id,matter_id=matter_id,user_id=user.id).first(): return False
    if user.role == "admin" or matter.created_by == user.id: return True
    return db.query(MatterMembership).filter_by(tenant_id=user.tenant_id,matter_id=matter_id,user_id=user.id).first() is not None

def require_matter_access(db: Session, user: User, matter_id: str) -> Matter:
    matter=db.query(Matter).filter_by(id=matter_id,tenant_id=user.tenant_id).first()
    if matter is None or not user_can_access_matter(db,user,matter_id): raise PermissionError("Matter access denied")
    return matter
