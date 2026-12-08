from datetime import datetime, timedelta, timezone
import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from src.core.config import get_settings
from src.core.database import get_db
from src.models.entities import User
password_hash=PasswordHasher()
oauth2=OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
def hash_password(password: str) -> str:
    if len(password)<12: raise ValueError("Password must be at least 12 characters")
    return password_hash.hash(password)
def verify_password(password: str, hashed: str) -> bool:
    try: return password_hash.verify(hashed,password)
    except VerifyMismatchError: return False
def create_token(user: User) -> str:
    s=get_settings(); now=datetime.now(timezone.utc)
    return jwt.encode({"sub":user.id,"tenant_id":user.tenant_id,"role":user.role,"iat":now,"exp":now+timedelta(minutes=s.jwt_access_minutes)},s.jwt_secret,algorithm="HS256")
def current_user(token: str=Depends(oauth2), db: Session=Depends(get_db)) -> User:
    try: payload=jwt.decode(token,get_settings().jwt_secret,algorithms=["HS256"])
    except jwt.PyJWTError: raise HTTPException(401,"Invalid or expired access token")
    user=db.get(User,payload.get("sub"))
    if not user or not user.is_active: raise HTTPException(401,"Inactive or unknown user")
    return user
def require_roles(*roles):
    def check(user: User=Depends(current_user)):
        if user.role not in roles: raise HTTPException(403,"Insufficient permissions")
        return user
    return check
