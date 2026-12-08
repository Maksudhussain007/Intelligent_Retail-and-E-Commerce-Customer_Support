import os
os.environ["DATABASE_URL"] = "sqlite+pysqlite:///:memory:"
from src.security.matter_access import can_access_matter

def test_matter_access_requires_same_tenant_and_assignment():
    args=dict(user_tenant_id="t1",matter_tenant_id="t1",user_id="u1",assigned_user_ids={"u1"})
    assert can_access_matter(**args)
    assert not can_access_matter(**{**args,"user_tenant_id":"t2"})
    assert not can_access_matter(**{**args,"assigned_user_ids":{"u2"}})

def test_ethical_wall_denies_access():
    args=dict(user_tenant_id="t1",matter_tenant_id="t1",user_id="u1",assigned_user_ids={"u1"},ethical_wall_user_ids={"u1"})
    assert not can_access_matter(**args)

def test_database_matter_membership_and_ethical_wall_are_enforced():
    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session
    from src.core.database import Base
    from src.models.entities import Tenant, User, Matter
    from src.models.legal_entities import MatterMembership, MatterEthicalWall
    engine=create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        tenant=Tenant(name="T");db.add(tenant);db.flush()
        owner=User(tenant_id=tenant.id,email="owner@example.test",password_hash="x",role="business_user")
        member=User(tenant_id=tenant.id,email="member@example.test",password_hash="x",role="business_user")
        outsider=User(tenant_id=tenant.id,email="outsider@example.test",password_hash="x",role="business_user")
        db.add_all([owner,member,outsider]);db.flush()
        matter=Matter(tenant_id=tenant.id,created_by=owner.id,name="Matter A",description="")
        db.add(matter);db.flush()
        db.add(MatterMembership(tenant_id=tenant.id,matter_id=matter.id,user_id=member.id,granted_by=owner.id));db.commit()
        from src.security.matter_access import user_can_access_matter
        assert user_can_access_matter(db,owner,matter.id)
        assert user_can_access_matter(db,member,matter.id)
        assert not user_can_access_matter(db,outsider,matter.id)
        db.add(MatterEthicalWall(tenant_id=tenant.id,matter_id=matter.id,user_id=member.id));db.commit()
        assert not user_can_access_matter(db,member,matter.id)
