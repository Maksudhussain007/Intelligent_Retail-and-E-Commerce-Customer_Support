"""Insurance Policy model."""

import uuid
from datetime import date, datetime, timezone

from sqlalchemy import Date, DateTime, Float, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.connection import Base


class Policy(Base):
    __tablename__ = "policies"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String(36), ForeignKey("tenants.id"), nullable=False, index=True)
    owner_user_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("users.id"), nullable=True, index=True)

    policy_number: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    policy_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)  # auto, health, property, travel
    insurer_name: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="active", nullable=False, index=True)
    effective_date: Mapped[date] = mapped_column(Date, nullable=False)
    expiry_date: Mapped[date] = mapped_column(Date, nullable=False)
    waiting_period_days: Mapped[int] = mapped_column(default=0, nullable=False)
    reporting_deadline_days: Mapped[int] = mapped_column(default=30, nullable=False)

    premium_amount: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    coverage_limit: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    deductible: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    co_pay: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    coinsurance_rate: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)

    jurisdiction: Mapped[str | None] = mapped_column(String(100), nullable=True)
    version: Mapped[str] = mapped_column(String(50), default="1.0", nullable=False)
    metadata_json: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    tenant = relationship("Tenant", back_populates="policies")
    terms = relationship("PolicyTerm", back_populates="policy", cascade="all, delete-orphan")
    insured_parties = relationship("InsuredParty", back_populates="policy", cascade="all, delete-orphan")
    claims = relationship("Claim", back_populates="policy")
    coverages = relationship("Coverage", back_populates="policy", cascade="all, delete-orphan")
    exclusions = relationship("Exclusion", back_populates="policy", cascade="all, delete-orphan")
