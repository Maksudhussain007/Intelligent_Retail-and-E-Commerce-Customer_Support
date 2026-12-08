"""PolicyTerm model for structured extracted clauses, limits, and endorsements."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.connection import Base


class PolicyTerm(Base):
    __tablename__ = "policy_terms"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String(36), ForeignKey("tenants.id"), nullable=False, index=True)
    policy_id: Mapped[str] = mapped_column(String(36), ForeignKey("policies.id"), nullable=False, index=True)
    document_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("documents.id"), nullable=True)

    term_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)  # coverage|exclusion|condition|endorsement|limit
    section: Mapped[str | None] = mapped_column(String(200), nullable=True)
    clause_number: Mapped[str | None] = mapped_column(String(100), nullable=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    limit_amount: Mapped[float | None] = mapped_column(Float, nullable=True)
    deductible_amount: Mapped[float | None] = mapped_column(Float, nullable=True)
    is_endorsement_override: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    page_number: Mapped[int | None] = mapped_column(Integer, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    policy = relationship("Policy", back_populates="terms")
