"""FastAPI dependencies for authentication, RBAC, and DB session."""

from dataclasses import dataclass

from fastapi import Depends, Header
from sqlalchemy.orm import Session

from src.core.exceptions import AuthenticationError, AuthorizationError
from src.database.repositories.user_repository import UserRepository
from src.database.session import get_db
from src.security.jwt_handler import decode_token
from src.security.rbac import has_permission


@dataclass
class CurrentUser:
    id: str
    tenant_id: str
    email: str
    full_name: str
    role: str


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> CurrentUser:
    if not authorization or not authorization.startswith("Bearer "):
        raise AuthenticationError("Missing or invalid Authorization header.")
    token = authorization.split(" ", 1)[1].strip()
    payload = decode_token(token, expected_type="access")
    user = UserRepository(db).get_by_id(payload["sub"], tenant_id=payload["tenant_id"])
    if not user or not user.is_active:
        raise AuthenticationError("User account not found or inactive.")
    return CurrentUser(
        id=user.id,
        tenant_id=user.tenant_id,
        email=user.email,
        full_name=user.full_name,
        role=user.role,
    )


def require_perm(permission: str):
    def _checker(user: CurrentUser = Depends(get_current_user)) -> CurrentUser:
        if not has_permission(user.role, permission):
            raise AuthorizationError(f"Role '{user.role}' lacks '{permission}'.")
        return user

    return _checker
