"""EligibilityCheck model persisting deterministic + AI eligibility results."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.connection import Base


class EligibilityCheck(Base):
    __tablename__ = "eligibility_checks"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String(36), ForeignKey("tenants.id"), nullable=False, index=True)
    claim_id: Mapped[str] = mapped_column(String(36), ForeignKey("claims.id"), nullable=False, index=True)
    policy_id: Mapped[str] = mapped_column(String(36), ForeignKey("policies.id"), nullable=False)

    is_eligible: Mapped[bool] = mapped_column(Boolean, nullable=False)
    policy_active_on_loss_date: Mapped[bool] = mapped_column(Boolean, nullable=False)
    within_waiting_period: Mapped[bool] = mapped_column(Boolean, nullable=False)
    within_reporting_deadline: Mapped[bool] = mapped_column(Boolean, nullable=False)
    within_coverage_limit: Mapped[bool] = mapped_column(Boolean, nullable=False)
    insured_party_verified: Mapped[bool] = mapped_column(Boolean, nullable=False)
    required_documents_complete: Mapped[bool] = mapped_column(Boolean, nullable=False)

    estimated_payout: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    deductible_applied: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    co_pay_applied: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    reasons: Mapped[list] = mapped_column(JSON, default=list, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    claim = relationship("Claim", back_populates="eligibility_checks")
