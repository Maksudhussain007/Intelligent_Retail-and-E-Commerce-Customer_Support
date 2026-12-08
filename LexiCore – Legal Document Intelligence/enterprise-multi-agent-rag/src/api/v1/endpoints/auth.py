from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.core.database import get_db
from src.models.entities import Tenant,User
from src.api.schemas.auth import RegisterRequest,LoginRequest,TokenResponse
from src.security.auth import hash_password,verify_password,create_token
router=APIRouter(prefix="/auth",tags=["authentication"])
@router.post("/register",response_model=TokenResponse)
def register(body:RegisterRequest,db:Session=Depends(get_db)):
    if db.query(User).filter_by(email=body.email).first(): raise HTTPException(409,"Email already registered")
    tenant=Tenant(name=body.tenant_name); db.add(tenant); db.flush()
    user=User(tenant_id=tenant.id,email=body.email,password_hash=hash_password(body.password),role="admin")
    db.add(user); db.commit(); db.refresh(user)
    return TokenResponse(access_token=create_token(user),role=user.role)
@router.post("/login",response_model=TokenResponse)
def login(body:LoginRequest,db:Session=Depends(get_db)):
    user=db.query(User).filter_by(email=body.email).first()
    if not user or not verify_password(body.password,user.password_hash): raise HTTPException(401,"Incorrect email or password")
    return TokenResponse(access_token=create_token(user),role=user.role)
