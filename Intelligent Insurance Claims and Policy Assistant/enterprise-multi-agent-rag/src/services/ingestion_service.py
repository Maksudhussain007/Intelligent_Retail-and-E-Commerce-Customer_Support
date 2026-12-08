"""Ingestion and indexing service managing document lifecycle stages."""

from sqlalchemy.orm import Session

from src.core.constants import IngestionStage
from src.database.models.chunk import Chunk
from src.database.repositories.document_repository import DocumentRepository
from src.pipelines.document_ingestion_pipeline import DocumentIngestionPipeline
from src.pipelines.preprocessing_pipeline import IndexingPipeline
from src.security.audit_logger import AuditLogger


class IngestionService:
    def __init__(self, store=None, embedder=None) -> None:
        self.ing_pipeline = DocumentIngestionPipeline()
        self.idx_pipeline = IndexingPipeline(store=store, embedder=embedder)

    def ingest_and_index(self, db: Session, tenant_id: str, document_id: str, actor_user_id: str) -> dict:
        repo = DocumentRepository(db)
        doc = repo.get_by_id(document_id, tenant_id)
        if not doc:
            from src.core.exceptions import ResourceNotFoundError

            raise ResourceNotFoundError(f"Document '{document_id}' not found.")

        try:
            repo.update_status(doc.id, tenant_id, IngestionStage.EXTRACTING.value)
            ing_res = self.ing_pipeline.run(
                {
                    "file_path": doc.storage_path,
                    "filename": doc.filename,
                }
            )
            if not ing_res.get("success") or not ing_res.get("is_valid"):
                err = "; ".join(ing_res.get("validation_errors") or [ing_res.get("error", "Ingestion failed")])
                repo.update_status(doc.id, tenant_id, IngestionStage.FAILED.value, error_message=err)
                return {"document_id": doc.id, "status": IngestionStage.FAILED.value, "error": err}

            doc.document_type = ing_res["document_type"]
            doc.metadata_json = ing_res.get("extracted_metadata", {})
            repo.update_status(doc.id, tenant_id, IngestionStage.INDEXING.value)

            idx_res = self.idx_pipeline.run(
                {
                    "tenant_id": tenant_id,
                    "document_id": doc.id,
                    "policy_id": doc.policy_id,
                    "filename": doc.filename,
                    "document_type": doc.document_type,
                    "version": doc.version,
                    "cleaned_text": ing_res["cleaned_text"],
                    "pages": ing_res.get("pages", []),
                }
            )

            db_chunks = [
                Chunk(
                    tenant_id=tenant_id,
                    document_id=doc.id,
                    policy_id=doc.policy_id,
                    chunk_index=c["chunk_index"],
                    content=c["content"],
                    section=c.get("section"),
                    clause_number=c.get("clause_number"),
                    heading_path=c.get("heading_path"),
                    page_number=c.get("page_number"),
                    chunk_role=c.get("chunk_role", "general"),
                    token_count=c.get("token_count", 0),
                    vector_id=c.get("vector_id"),
                    metadata_json=c.get("metadata", {}),
                )
                for c in idx_res.get("chunks", [])
            ]
            if db_chunks:
                repo.add_chunks(db_chunks)

            repo.update_status(
                doc.id,
                tenant_id,
                IngestionStage.COMPLETED.value,
                chunk_count=len(db_chunks),
            )
            AuditLogger(db).log(
                tenant_id=tenant_id,
                actor_user_id=actor_user_id,
                action="document_ingested",
                resource_type="document",
                resource_id=doc.id,
                details={"chunk_count": len(db_chunks), "document_type": doc.document_type},
            )
            return {
                "document_id": doc.id,
                "status": IngestionStage.COMPLETED.value,
                "document_type": doc.document_type,
                "chunk_count": len(db_chunks),
            }
        except Exception as exc:
            repo.update_status(doc.id, tenant_id, IngestionStage.FAILED.value, error_message=str(exc))
            raise
