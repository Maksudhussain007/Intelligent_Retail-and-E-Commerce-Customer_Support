"""Authentication endpoints: register, login, refresh."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.schemas.auth_schema import LoginRequest, RefreshRequest, RegisterRequest, TokenResponse
from src.core.constants import UserRole
from src.core.exceptions import AuthenticationError, ValidationError
from src.database.repositories.user_repository import UserRepository
from src.database.session import get_db
from src.security.audit_logger import AuditLogger
from src.security.authentication import hash_password, verify_password
from src.security.jwt_handler import create_token, decode_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse)
def register(body: RegisterRequest, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    if repo.get_by_email(body.email):
        raise ValidationError("Email is already registered.")
    tenant = repo.get_tenant_by_slug(body.tenant_slug)
    if not tenant:
        tenant = repo.create_tenant(name=body.tenant_slug.replace("-", " ").title(), slug=body.tenant_slug)
    role = body.role if body.role in {r.value for r in UserRole} else UserRole.CUSTOMER.value
    user = repo.create_user(
        tenant_id=tenant.id,
        email=body.email,
        full_name=body.full_name,
        hashed_password=hash_password(body.password),
        role=role,
    )
    AuditLogger(db).log(tenant.id, "user_registered", "user", user.id, actor_user_id=user.id)
    return TokenResponse(
        access_token=create_token(user.id, tenant.id, user.role, "access"),
        refresh_token=create_token(user.id, tenant.id, user.role, "refresh"),
        user_id=user.id,
        tenant_id=tenant.id,
        role=user.role,
        full_name=user.full_name,
        email=user.email,
    )


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    user = repo.get_by_email(body.email)
    if not user or not verify_password(body.password, user.hashed_password):
        raise AuthenticationError("Invalid email or password.")
    AuditLogger(db).log(user.tenant_id, "user_login", "user", user.id, actor_user_id=user.id)
    return TokenResponse(
        access_token=create_token(user.id, user.tenant_id, user.role, "access"),
        refresh_token=create_token(user.id, user.tenant_id, user.role, "refresh"),
        user_id=user.id,
        tenant_id=user.tenant_id,
        role=user.role,
        full_name=user.full_name,
        email=user.email,
    )


@router.post("/refresh", response_model=TokenResponse)
def refresh(body: RefreshRequest, db: Session = Depends(get_db)):
    payload = decode_token(body.refresh_token, expected_type="refresh")
    user = UserRepository(db).get_by_id(payload["sub"], tenant_id=payload["tenant_id"])
    if not user:
        raise AuthenticationError("User not found.")
    return TokenResponse(
        access_token=create_token(user.id, user.tenant_id, user.role, "access"),
        refresh_token=create_token(user.id, user.tenant_id, user.role, "refresh"),
        user_id=user.id,
        tenant_id=user.tenant_id,
        role=user.role,
        full_name=user.full_name,
        email=user.email,
    )
