"""Typed legal records; persistence mappings are maintained in SQLAlchemy entities."""
from dataclasses import dataclass, field
from typing import Any

@dataclass
class TenantRecord: id: str; name: str
@dataclass
class MatterRecord: id: str; tenant_id: str; name: str; assigned_users: set[str] = field(default_factory=set)
@dataclass
class ContractRecord: id: str; tenant_id: str; matter_id: str; title: str; version: str = "1"; metadata: dict[str,Any] = field(default_factory=dict)
@dataclass
class ClauseRecord: id: str; tenant_id: str; matter_id: str; contract_id: str; clause_number: str; text: str
@dataclass
class ObligationRecord: id: str; tenant_id: str; matter_id: str; contract_id: str; description: str; due_date: str|None = None
@dataclass
class RegulationRecord: id: str; jurisdiction: str; title: str; version_date: str
@dataclass
class ReviewDecision: id: str; reviewer_id: str; status: str; rationale: str
