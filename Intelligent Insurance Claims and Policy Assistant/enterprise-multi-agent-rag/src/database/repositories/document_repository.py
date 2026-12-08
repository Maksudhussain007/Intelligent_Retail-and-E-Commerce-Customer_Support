"""Document and Chunk repository with tenant and permission filtering."""

from sqlalchemy.orm import Session

from src.database.models.chunk import Chunk
from src.database.models.document import Document
from src.database.models.document_permission import DocumentPermission


class DocumentRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_document(self, **kwargs) -> Document:
        doc = Document(**kwargs)
        self.db.add(doc)
        self.db.commit()
        self.db.refresh(doc)
        return doc

    def get_by_id(self, document_id: str, tenant_id: str) -> Document | None:
        return (
            self.db.query(Document)
            .filter(Document.id == document_id, Document.tenant_id == tenant_id)
            .first()
        )

    def list_by_tenant(
        self, tenant_id: str, policy_id: str | None = None, skip: int = 0, limit: int = 100
    ) -> list[Document]:
        q = self.db.query(Document).filter(Document.tenant_id == tenant_id)
        if policy_id:
            q = q.filter(Document.policy_id == policy_id)
        return q.order_by(Document.created_at.desc()).offset(skip).limit(limit).all()

    def get_by_hash(self, tenant_id: str, content_hash: str) -> Document | None:
        return (
            self.db.query(Document)
            .filter(Document.tenant_id == tenant_id, Document.content_hash == content_hash)
            .first()
        )

    def update_status(
        self,
        document_id: str,
        tenant_id: str,
        status: str,
        error_message: str | None = None,
        chunk_count: int | None = None,
    ) -> Document | None:
        doc = self.get_by_id(document_id, tenant_id)
        if not doc:
            return None
        doc.ingestion_status = status
        if error_message is not None:
            doc.error_message = error_message
        if chunk_count is not None:
            doc.chunk_count = chunk_count
        self.db.commit()
        self.db.refresh(doc)
        return doc

    def delete_document(self, document_id: str, tenant_id: str) -> bool:
        doc = self.get_by_id(document_id, tenant_id)
        if not doc:
            return False
        self.db.delete(doc)
        self.db.commit()
        return True

    def add_chunks(self, chunks: list[Chunk]) -> list[Chunk]:
        self.db.add_all(chunks)
        self.db.commit()
        return chunks

    def get_chunks_by_document(self, document_id: str, tenant_id: str) -> list[Chunk]:
        return (
            self.db.query(Chunk)
            .filter(Chunk.document_id == document_id, Chunk.tenant_id == tenant_id)
            .order_by(Chunk.chunk_index.asc())
            .all()
        )

    def grant_permission(
        self,
        tenant_id: str,
        document_id: str,
        user_id: str | None = None,
        role: str | None = None,
        can_read: bool = True,
        can_write: bool = False,
    ) -> DocumentPermission:
        perm = DocumentPermission(
            tenant_id=tenant_id,
            document_id=document_id,
            user_id=user_id,
            role=role,
            can_read=can_read,
            can_write=can_write,
        )
        self.db.add(perm)
        self.db.commit()
        self.db.refresh(perm)
        return perm
