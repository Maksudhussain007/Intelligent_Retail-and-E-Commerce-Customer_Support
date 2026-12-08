"""Document upload, listing, chunk viewing, and deletion endpoints."""

from pathlib import Path
from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from src.api.dependencies import CurrentUser, get_current_user
from src.api.schemas.document_schema import DocumentResponse
from src.core.constants import DocumentType, IngestionStage
from src.core.exceptions import ResourceNotFoundError, ValidationError
from src.core.settings import get_settings
from src.database.repositories.document_repository import DocumentRepository
from src.database.session import get_db
from src.security.audit_logger import AuditLogger
from src.utils.file_utils import ensure_directory, generate_safe_storage_name, sanitize_filename, validate_file_extension
from src.utils.hashing_utils import sha256_bytes

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    policy_id: str | None = Form(default=None),
    document_type: str = Form(default=DocumentType.UNKNOWN.value),
    version: str = Form(default="1.0"),
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    orig_name = sanitize_filename(file.filename or "upload.txt")
    if not validate_file_extension(orig_name):
        raise ValidationError(f"Unsupported file extension for '{orig_name}'.")

    content = await file.read()
    if not content:
        raise ValidationError("Uploaded file is empty.")

    settings = get_settings()
    upload_dir = ensure_directory(Path(settings.UPLOAD_DIR) / user.tenant_id)
    safe_name = generate_safe_storage_name(orig_name)
    dest = upload_dir / safe_name
    dest.write_bytes(content)

    doc = DocumentRepository(db).create_document(
        tenant_id=user.tenant_id,
        policy_id=policy_id,
        uploaded_by=user.id,
        filename=orig_name,
        storage_path=str(dest),
        mime_type=file.content_type or "application/octet-stream",
        file_size_bytes=len(content),
        content_hash=sha256_bytes(content),
        document_type=document_type,
        ingestion_status=IngestionStage.UPLOADING.value,
        version=version,
    )
    AuditLogger(db).log(user.tenant_id, "document_uploaded", "document", doc.id, actor_user_id=user.id)
    return doc


@router.get("", response_model=list[DocumentResponse])
def list_documents(
    policy_id: str | None = None,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return DocumentRepository(db).list_by_tenant(user.tenant_id, policy_id=policy_id)


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    doc = DocumentRepository(db).get_by_id(document_id, user.tenant_id)
    if not doc:
        raise ResourceNotFoundError("Document not found.")
    return doc


@router.get("/{document_id}/chunks")
def get_document_chunks(
    document_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    repo = DocumentRepository(db)
    doc = repo.get_by_id(document_id, user.tenant_id)
    if not doc:
        raise ResourceNotFoundError("Document not found.")
    chunks = repo.get_chunks_by_document(document_id, user.tenant_id)
    return [
        {
            "id": c.id,
            "chunk_index": c.chunk_index,
            "section": c.section,
            "clause_number": c.clause_number,
            "chunk_role": c.chunk_role,
            "page_number": c.page_number,
            "content": c.content,
        }
        for c in chunks
    ]


@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    user: CurrentUser = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    ok = DocumentRepository(db).delete_document(document_id, user.tenant_id)
    if not ok:
        raise ResourceNotFoundError("Document not found.")
    AuditLogger(db).log(user.tenant_id, "document_deleted", "document", document_id, actor_user_id=user.id)
    return {"deleted": True, "document_id": document_id}
