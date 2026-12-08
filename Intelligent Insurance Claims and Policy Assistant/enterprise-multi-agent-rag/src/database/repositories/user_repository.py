"""User and Tenant repository with tenant-scoped queries."""

from sqlalchemy.orm import Session

from src.database.models.tenant import Tenant
from src.database.models.user import User


class UserRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_tenant_by_id(self, tenant_id: str) -> Tenant | None:
        return self.db.query(Tenant).filter(Tenant.id == tenant_id).first()

    def get_tenant_by_slug(self, slug: str) -> Tenant | None:
        return self.db.query(Tenant).filter(Tenant.slug == slug).first()

    def create_tenant(self, name: str, slug: str) -> Tenant:
        tenant = Tenant(name=name, slug=slug)
        self.db.add(tenant)
        self.db.commit()
        self.db.refresh(tenant)
        return tenant

    def get_by_id(self, user_id: str, tenant_id: str | None = None) -> User | None:
        q = self.db.query(User).filter(User.id == user_id)
        if tenant_id is not None:
            q = q.filter(User.tenant_id == tenant_id)
        return q.first()

    def get_by_email(self, email: str) -> User | None:
        return self.db.query(User).filter(User.email == email.lower()).first()

    def list_by_tenant(self, tenant_id: str, skip: int = 0, limit: int = 100) -> list[User]:
        return (
            self.db.query(User)
            .filter(User.tenant_id == tenant_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_user(
        self,
        tenant_id: str,
        email: str,
        full_name: str,
        hashed_password: str,
        role: str,
    ) -> User:
        user = User(
            tenant_id=tenant_id,
            email=email.lower(),
            full_name=full_name,
            hashed_password=hashed_password,
            role=role,
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def update_role(self, user_id: str, tenant_id: str, new_role: str) -> User | None:
        user = self.get_by_id(user_id, tenant_id=tenant_id)
        if not user:
            return None
        user.role = new_role
        self.db.commit()
        self.db.refresh(user)
        return user
