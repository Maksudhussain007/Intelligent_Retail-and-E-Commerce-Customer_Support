"""SQLite-backed integration test for tenant/matter scoped legal API workflows."""
import os
os.environ["DATABASE_URL"]="sqlite+pysqlite:///:memory:"
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from src.api.main import app
from src.core.database import Base,get_db
from src.models import entities,legal_entities  # noqa: F401

engine=create_engine("sqlite://",connect_args={"check_same_thread":False},poolclass=StaticPool)
Base.metadata.create_all(engine)
TestingSession=sessionmaker(bind=engine,autoflush=False,autocommit=False)
def override_db():
    db=TestingSession()
    try:yield db
    finally:db.close()
app.dependency_overrides[get_db]=override_db

def test_register_upload_contract_review_and_reviewer_decision():
    with TestClient(app) as client:
        registered=client.post("/api/v1/auth/register",json={"tenant_name":"Test Tenant","email":"legal-user@example.com","password":"Strong-Password-123!"})
        assert registered.status_code==200,registered.text
        headers={"Authorization":f"Bearer {registered.json()['access_token']}"}
        matter=client.post("/api/v1/matters",headers=headers,json={"name":"Test Matter","description":"Synthetic test"})
        assert matter.status_code==200,matter.text
        matter_id=matter.json()["id"]
        text=b"SYNTHETIC AGREEMENT\n1.1 Confidentiality\nEach party shall protect Confidential Information.\n1.2 Termination\nEither party may terminate on thirty days notice."
        upload=client.post("/api/v1/documents/upload",headers=headers,data={"matter_id":matter_id},files={"file":("test.txt",text,"text/plain")})
        assert upload.status_code==200,upload.text
        document_id=upload.json()["document_id"]
        contract=client.post("/api/v1/contracts",headers=headers,json={"matter_id":matter_id,"title":"Synthetic Contract","document_id":document_id})
        assert contract.status_code==200,contract.text
        contract_id=contract.json()["id"]
        reviewed=client.post(f"/api/v1/contracts/{contract_id}/review",headers=headers)
        assert reviewed.status_code==200,reviewed.text
        assert reviewed.json()["clause_count"]==2
        clauses=client.get(f"/api/v1/contracts/{contract_id}/clauses",headers=headers)
        assert clauses.status_code==200 and len(clauses.json())==2
        review=client.post("/api/v1/legal-review",headers=headers,json={"matter_id":matter_id})
        assert review.status_code==200,review.text
        decision=client.post(f"/api/v1/legal-review/{review.json()['id']}/decision",headers=headers,json={"action":"accept","rationale":"Reviewed synthetic test evidence."})
        assert decision.status_code==200,decision.text
        assert decision.json()["decision"]=="accept"
