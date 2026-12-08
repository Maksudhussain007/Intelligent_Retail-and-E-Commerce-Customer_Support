from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any

class RiskLevel(StrEnum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"
    INSUFFICIENT = "Insufficient information"

class ComplianceStatus(StrEnum):
    SATISFIED = "Satisfied"
    PARTIAL = "Partially satisfied"
    GAP = "Gap"
    NA = "Not applicable"
    REVIEW = "Needs human review"

@dataclass
class Citation:
    document_id: str
    document_name: str
    version: str = "1"
    clause_number: str | None = None
    page: int | None = None
    chunk_id: str | None = None
    quote: str = ""

@dataclass
class LegalFinding:
    finding_type: str
    title: str
    description: str
    risk: RiskLevel = RiskLevel.INSUFFICIENT
    citations: list[Citation] = field(default_factory=list)
    requires_review: bool = True
    metadata: dict[str, Any] = field(default_factory=dict)
