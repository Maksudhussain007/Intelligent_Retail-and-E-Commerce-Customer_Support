import uuid
from datetime import datetime, timezone
from sqlalchemy import String, DateTime, ForeignKey, Text, JSON, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.database import Base

def uid(): return str(uuid.uuid4())
def now(): return datetime.now(timezone.utc)
class Tenant(Base):
    __tablename__="tenants"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    name: Mapped[str]=mapped_column(String(200),nullable=False)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class User(Base):
    __tablename__="users"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    tenant_id: Mapped[str]=mapped_column(ForeignKey("tenants.id"),index=True)
    email: Mapped[str]=mapped_column(String(320),unique=True,index=True)
    password_hash: Mapped[str]=mapped_column(String(255))
    role: Mapped[str]=mapped_column(String(40),default="business_user")
    is_active: Mapped[bool]=mapped_column(Boolean,default=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class Matter(Base):
    __tablename__="matters"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    tenant_id: Mapped[str]=mapped_column(ForeignKey("tenants.id"),index=True)
    created_by: Mapped[str|None]=mapped_column(ForeignKey("users.id"),nullable=True,index=True)
    name: Mapped[str]=mapped_column(String(250),nullable=False)
    description: Mapped[str]=mapped_column(Text,default="")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class Document(Base):
    __tablename__="documents"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    tenant_id: Mapped[str]=mapped_column(ForeignKey("tenants.id"),index=True)
    matter_id: Mapped[str|None]=mapped_column(ForeignKey("matters.id"),nullable=True,index=True)
    uploaded_by: Mapped[str]=mapped_column(ForeignKey("users.id"))
    name: Mapped[str]=mapped_column(String(255))
    document_type: Mapped[str]=mapped_column(String(60),default="contract")
    version: Mapped[str]=mapped_column(String(40),default="1")
    extracted_text: Mapped[str]=mapped_column(Text,default="")
    status: Mapped[str]=mapped_column(String(40),default="uploaded")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class AgentExecution(Base):
    __tablename__="agent_executions"
    id: Mapped[str]=mapped_column(String(36),primary_key=True,default=uid)
    tenant_id: Mapped[str]=mapped_column(ForeignKey("tenants.id"),index=True)
    user_id: Mapped[str]=mapped_column(ForeignKey("users.id"))
    intent: Mapped[str]=mapped_column(String(80))
    trace: Mapped[dict]=mapped_column(JSON,default=dict)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
