"""Claim model for insurance claim submissions and lifecycle."""

import uuid
from datetime import date, datetime, timezone

from sqlalchemy import Date, DateTime, Float, ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.constants import ClaimStatus
from src.database.connection import Base


class Claim(Base):
    __tablename__ = "claims"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String(36), ForeignKey("tenants.id"), nullable=False, index=True)
    policy_id: Mapped[str] = mapped_column(String(36), ForeignKey("policies.id"), nullable=False, index=True)
    claimant_user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    assigned_adjuster_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("users.id"), nullable=True, index=True)

    claim_number: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    claim_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    incident_date: Mapped[date] = mapped_column(Date, nullable=False)
    reported_date: Mapped[date] = mapped_column(Date, nullable=False)
    incident_description: Mapped[str] = mapped_column(Text, nullable=False)
    claimed_amount: Mapped[float] = mapped_column(Float, nullable=False)
    recommended_payout: Mapped[float | None] = mapped_column(Float, nullable=True)

    status: Mapped[str] = mapped_column(String(50), default=ClaimStatus.SUBMITTED.value, nullable=False, index=True)
    requires_human_review: Mapped[bool] = mapped_column(default=False, nullable=False)
    escalation_reason: Mapped[str | None] = mapped_column(String(500), nullable=True)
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

    policy = relationship("Policy", back_populates="claims")
    claim_documents = relationship("ClaimDocument", back_populates="claim", cascade="all, delete-orphan")
    checklist_items = relationship("ClaimChecklistItem", back_populates="claim", cascade="all, delete-orphan")
    coverage_analyses = relationship("CoverageAnalysis", back_populates="claim", cascade="all, delete-orphan")
    eligibility_checks = relationship("EligibilityCheck", back_populates="claim", cascade="all, delete-orphan")
    adjuster_decisions = relationship("AdjusterDecision", back_populates="claim", cascade="all, delete-orphan")
