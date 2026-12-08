"""Seed demo tenant, users (admin, adjuster, customer), synthetic policies, and sample claims."""

from datetime import date
from pathlib import Path

from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
from src.agents.indexing_agent.agent import IndexingAgent
from src.core.constants import ClaimStatus, UserRole
from src.core.settings import BASE_DIR
from src.database.repositories.claim_repository import ClaimRepository
from src.database.repositories.document_repository import DocumentRepository
from src.database.repositories.policy_repository import PolicyRepository
from src.database.repositories.user_repository import UserRepository
from src.database.session import SessionLocal, init_db
from src.security.authentication import hash_password
from src.utils.hashing_utils import sha256_bytes


def seed() -> dict:
    init_db()
    db = SessionLocal()
    try:
        u_repo = UserRepository(db)
        p_repo = PolicyRepository(db)
        c_repo = ClaimRepository(db)
        d_repo = DocumentRepository(db)

        tenant = u_repo.get_tenant_by_slug("demo-insurer")
        if not tenant:
            tenant = u_repo.create_tenant("Demo Fictional Insurer", "demo-insurer")

        def ensure_user(email: str, name: str, role: str):
            u = u_repo.get_by_email(email)
            if not u:
                u = u_repo.create_user(
                    tenant_id=tenant.id,
                    email=email,
                    full_name=name,
                    hashed_password=hash_password("DemoPass123!"),
                    role=role,
                )
            return u

        admin = ensure_user("admin@demo-insurer.local", "Alex Admin", UserRole.ADMIN.value)
        adjuster = ensure_user("adjuster@demo-insurer.local", "Jordan Adjuster", UserRole.CLAIMS_ADJUSTER.value)
        customer = ensure_user("customer@demo-insurer.local", "Jane Policyholder", UserRole.CUSTOMER.value)

        auto_pol = p_repo.get_by_number("AUTO-2026-001", tenant.id)
        if not auto_pol:
            auto_pol = p_repo.create_policy(
                tenant_id=tenant.id,
                owner_user_id=customer.id,
                policy_number="AUTO-2026-001",
                policy_type="auto",
                insurer_name="Acme Fictional Mutual Insurance Co.",
                effective_date=date(2026, 1, 1),
                expiry_date=date(2026, 12, 31),
                waiting_period_days=0,
                reporting_deadline_days=30,
                premium_amount=1450.0,
                coverage_limit=50000.0,
                deductible=500.0,
            )
            p_repo.add_insured_party(
                tenant_id=tenant.id,
                policy_id=auto_pol.id,
                user_id=customer.id,
                full_name="Jane Policyholder",
                is_primary=True,
            )

        health_pol = p_repo.get_by_number("HLTH-2026-002", tenant.id)
        if not health_pol:
            health_pol = p_repo.create_policy(
                tenant_id=tenant.id,
                owner_user_id=customer.id,
                policy_number="HLTH-2026-002",
                policy_type="health",
                insurer_name="Acme Fictional Health Assurance Co.",
                effective_date=date(2026, 1, 1),
                expiry_date=date(2026, 12, 31),
                waiting_period_days=30,
                reporting_deadline_days=60,
                premium_amount=3600.0,
                coverage_limit=100000.0,
                deductible=1000.0,
                co_pay=40.0,
                coinsurance_rate=0.10,
            )
            p_repo.add_insured_party(
                tenant_id=tenant.id,
                policy_id=health_pol.id,
                user_id=customer.id,
                full_name="Jane Policyholder",
                is_primary=True,
            )

        sample_files = [
            (BASE_DIR / "data" / "sample_insurance" / "fictional_auto_policy.txt", auto_pol.id),
            (BASE_DIR / "data" / "sample_insurance" / "fictional_auto_endorsement.txt", auto_pol.id),
            (BASE_DIR / "data" / "sample_insurance" / "fictional_health_policy.txt", health_pol.id),
        ]
        for fpath, pol_id in sample_files:
            if not fpath.exists():
                continue
            raw_bytes = fpath.read_bytes()
            fhash = sha256_bytes(raw_bytes)
            if d_repo.get_by_hash(tenant.id, fhash):
                continue
            ing = DocumentIngestionAgent().execute({"file_path": str(fpath), "filename": fpath.name}).output
            doc = d_repo.create_document(
                tenant_id=tenant.id,
                policy_id=pol_id,
                uploaded_by=admin.id,
                filename=fpath.name,
                storage_path=str(fpath),
                mime_type="text/plain",
                file_size_bytes=len(raw_bytes),
                content_hash=fhash,
                document_type=ing["document_type"],
                ingestion_status="completed",
            )
            idx = IndexingAgent().execute(
                {
                    "tenant_id": tenant.id,
                    "document_id": doc.id,
                    "policy_id": pol_id,
                    "filename": fpath.name,
                    "document_type": ing["document_type"],
                    "cleaned_text": ing["cleaned_text"],
                    "pages": ing["pages"],
                }
            ).output
            d_repo.update_status(doc.id, tenant.id, "completed", chunk_count=idx["total_chunks"])

        existing_claims = c_repo.list_claims(tenant.id)
        if not existing_claims:
            c_repo.create_claim(
                tenant_id=tenant.id,
                policy_id=auto_pol.id,
                claimant_user_id=customer.id,
                assigned_adjuster_id=adjuster.id,
                claim_number="CLM-DEMO-001",
                claim_type="auto_accident",
                incident_date=date(2026, 6, 10),
                reported_date=date(2026, 6, 11),
                incident_description="Rear-end collision at highway intersection causing bumper and trunk damage.",
                claimed_amount=4200.0,
                status=ClaimStatus.SUBMITTED.value,
            )

        return {
            "tenant_id": tenant.id,
            "users": [admin.email, adjuster.email, customer.email],
            "policies": [auto_pol.policy_number, health_pol.policy_number],
        }
    finally:
        db.close()


if __name__ == "__main__":
    print(seed())
