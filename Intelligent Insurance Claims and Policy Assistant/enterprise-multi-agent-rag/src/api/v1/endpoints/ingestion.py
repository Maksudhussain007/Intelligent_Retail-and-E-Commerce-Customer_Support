"""Ingestion start and status endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user
from src.core.exceptions import ResourceNotFoundError
from src.database.repositories.document_repository import DocumentRepository
from src.database.session import get_db
from src.services.ingestion_service import IngestionService

router = APIRouter(prefix="/ingestion", tags=["ingestion"])


@router.post("/{document_id}/start")
def start_ingestion(
    document_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return IngestionService().ingest_and_index(db, user.tenant_id, document_id, user.id)


@router.get("/{document_id}/status")
def ingestion_status(
    document_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    doc = DocumentRepository(db).get_by_id(document_id, user.tenant_id)
    if not doc:
        raise ResourceNotFoundError("Document not found.")
    return {
        "document_id": doc.id,
        "status": doc.ingestion_status,
        "document_type": doc.document_type,
        "chunk_count": doc.chunk_count,
        "error_message": doc.error_message,
    }
