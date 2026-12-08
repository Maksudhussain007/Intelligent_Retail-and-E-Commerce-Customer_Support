"""Background ingestion task (runs via Celery or in-process fallback)."""

from src.database.session import SessionLocal
from src.services.ingestion_service import IngestionService


def run_ingestion_task(tenant_id: str, document_id: str, actor_user_id: str) -> dict:
    db = SessionLocal()
    try:
        return IngestionService().ingest_and_index(db, tenant_id, document_id, actor_user_id)
    finally:
        db.close()
