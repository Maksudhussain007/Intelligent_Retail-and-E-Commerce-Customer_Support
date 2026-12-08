"""Indexing and retrieval endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user
from src.database.session import get_db
from src.services.document_service import IndexingService, RetrievalService

router = APIRouter(prefix="/indexing", tags=["indexing"])


@router.get("/{document_id}/chunks")
def get_chunks(document_id: str, user: CurrentUser = Depends(get_current_user), db: Session = Depends(get_db)):
    chunks = IndexingService().get_chunks(db, user.tenant_id, document_id)
    return [{"id": c.id, "chunk_index": c.chunk_index, "chunk_role": c.chunk_role, "section": c.section} for c in chunks]
