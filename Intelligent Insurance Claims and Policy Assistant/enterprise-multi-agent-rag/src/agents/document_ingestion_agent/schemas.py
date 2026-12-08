"""Document Ingestion Agent schemas and prompts."""

from pydantic import BaseModel, Field

from src.core.constants import DocumentType


class IngestionAgentOutput(BaseModel):
    document_type: DocumentType
    cleaned_text: str
    content_hash: str
    is_duplicate: bool = False
    is_valid: bool = True
    validation_errors: list[str] = Field(default_factory=list)
    extracted_metadata: dict = Field(default_factory=dict)
    pii_detected_types: list[str] = Field(default_factory=list)
    pages: list[dict] = Field(default_factory=list)
