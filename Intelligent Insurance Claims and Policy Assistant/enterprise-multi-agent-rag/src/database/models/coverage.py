"""Coverage model representing structured coverage sections for a policy."""

import uuid
from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database.connection import Base


class Coverage(Base):
    __tablename__ = "coverages"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tenant_id: Mapped[str] = mapped_column(String(36), ForeignKey("tenants.id"), nullable=False, index=True)
    policy_id: Mapped[str] = mapped_column(String(36), ForeignKey("policies.id"), nullable=False, index=True)

    coverage_name: Mapped[str] = mapped_column(String(200), nullable=False)
    coverage_code: Mapped[str | None] = mapped_column(String(80), nullable=True)
    clause_number: Mapped[str | None] = mapped_column(String(80), nullable=True)
    limit_amount: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    sub_limit_amount: Mapped[float | None] = mapped_column(Float, nullable=True)
    deductible_amount: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    policy = relationship("Policy", back_populates="coverages")
