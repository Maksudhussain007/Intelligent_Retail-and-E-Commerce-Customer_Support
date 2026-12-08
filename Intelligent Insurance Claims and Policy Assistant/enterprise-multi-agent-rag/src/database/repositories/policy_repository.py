"""Policy repository with tenant and owner filtering."""

from sqlalchemy.orm import Session

from src.database.models.coverage import Coverage
from src.database.models.exclusion import Exclusion
from src.database.models.insured_party import InsuredParty
from src.database.models.policy import Policy
from src.database.models.policy_term import PolicyTerm


class PolicyRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_policy(self, **kwargs) -> Policy:
        policy = Policy(**kwargs)
        self.db.add(policy)
        self.db.commit()
        self.db.refresh(policy)
        return policy

    def get_by_id(self, policy_id: str, tenant_id: str) -> Policy | None:
        return (
            self.db.query(Policy)
            .filter(Policy.id == policy_id, Policy.tenant_id == tenant_id)
            .first()
        )

    def get_by_number(self, policy_number: str, tenant_id: str) -> Policy | None:
        return (
            self.db.query(Policy)
            .filter(Policy.policy_number == policy_number, Policy.tenant_id == tenant_id)
            .first()
        )

    def list_policies(
        self, tenant_id: str, owner_user_id: str | None = None, skip: int = 0, limit: int = 100
    ) -> list[Policy]:
        q = self.db.query(Policy).filter(Policy.tenant_id == tenant_id)
        if owner_user_id is not None:
            q = q.filter(Policy.owner_user_id == owner_user_id)
        return q.order_by(Policy.created_at.desc()).offset(skip).limit(limit).all()

    def add_insured_party(self, **kwargs) -> InsuredParty:
        party = InsuredParty(**kwargs)
        self.db.add(party)
        self.db.commit()
        self.db.refresh(party)
        return party

    def add_coverage(self, **kwargs) -> Coverage:
        cov = Coverage(**kwargs)
        self.db.add(cov)
        self.db.commit()
        self.db.refresh(cov)
        return cov

    def add_exclusion(self, **kwargs) -> Exclusion:
        exc = Exclusion(**kwargs)
        self.db.add(exc)
        self.db.commit()
        self.db.refresh(exc)
        return exc

    def add_policy_term(self, **kwargs) -> PolicyTerm:
        term = PolicyTerm(**kwargs)
        self.db.add(term)
        self.db.commit()
        self.db.refresh(term)
        return term
