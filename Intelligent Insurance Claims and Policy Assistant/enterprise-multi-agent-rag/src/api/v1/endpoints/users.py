"""Users endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user, require_perm
from src.database.repositories.user_repository import UserRepository
from src.database.session import get_db

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
def get_me(user: CurrentUser = Depends(get_current_user)):
    return {
        "id": user.id,
        "tenant_id": user.tenant_id,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role,
    }


@router.get("")
def list_users(
    user: CurrentUser = Depends(require_perm("admin:manage_users")),
    db: Session = Depends(get_db),
):
    users = UserRepository(db).list_by_tenant(user.tenant_id)
    return [
        {"id": u.id, "email": u.email, "full_name": u.full_name, "role": u.role, "is_active": u.is_active}
        for u in users
    ]
