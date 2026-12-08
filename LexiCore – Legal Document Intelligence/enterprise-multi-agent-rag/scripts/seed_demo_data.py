"""Seed one clearly fictional demo tenant, matter, NDA and contract record."""
import os
from pathlib import Path
from src.core.database import Base,engine,SessionLocal
from src.models import entities,legal_entities  # noqa: F401
from src.models.entities import Tenant,User,Matter,Document
from src.models.legal_entities import Contract
from src.security.auth import hash_password

def seed_demo_data():
    password=os.environ.get("DEMO_ADMIN_PASSWORD")
    if not password or len(password)<12:raise RuntimeError("Set DEMO_ADMIN_PASSWORD to a value of at least 12 characters")
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        email=os.environ.get("DEMO_ADMIN_EMAIL","admin@lexicore.local")
        user=db.query(User).filter_by(email=email).first()
        if user:return {"tenant_id":user.tenant_id,"user_id":user.id,"created":False}
        tenant=Tenant(name="Fictional Demo Tenant");db.add(tenant);db.flush()
        user=User(tenant_id=tenant.id,email=email,password_hash=hash_password(password),role="admin");db.add(user);db.flush()
        matter=Matter(tenant_id=tenant.id,created_by=user.id,name="Fictional Demo Matter",description="Synthetic data only");db.add(matter);db.flush()
        sample=Path("data/sample_legal/fictional_nda.txt").read_text()
        doc=Document(tenant_id=tenant.id,matter_id=matter.id,uploaded_by=user.id,name="fictional_nda.txt",document_type="nda",extracted_text=sample,status="extracted");db.add(doc);db.flush()
        contract=Contract(tenant_id=tenant.id,matter_id=matter.id,document_id=doc.id,title="Fictional NDA",contract_type="nda",version="1");db.add(contract);db.commit()
        return {"tenant_id":tenant.id,"user_id":user.id,"matter_id":matter.id,"document_id":doc.id,"contract_id":contract.id,"created":True}
if __name__=="__main__":print(seed_demo_data())
