"""Agent 02: Document Ingestion Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.document_ingestion_agent.document_classifier import (
    ContentCleaner,
    DocumentClassifier,
    DocumentParser,
    DocumentValidator,
    DuplicateDetector,
    MetadataExtractor,
)
from src.agents.document_ingestion_agent.schemas import IngestionAgentOutput


class DocumentIngestionAgent(BaseAgent):
    name = "document_ingestion_agent"

    def __init__(self) -> None:
        self.parser = DocumentParser()
        self.classifier = DocumentClassifier()
        self.validator = DocumentValidator()
        self.cleaner = ContentCleaner()
        self.extractor = MetadataExtractor()
        self.dedup = DuplicateDetector()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        file_path = payload.get("file_path")
        raw_text = payload.get("raw_text")
        filename = payload.get("filename", "document.txt")
        known_hashes = set(payload.get("known_hashes", []))

        pages = [{"page_number": 1, "text": raw_text or ""}]
        if file_path and not raw_text:
            loaded = self.parser.parse_file(file_path)
            raw_text = loaded.content
            pages = loaded.pages

        raw_text = raw_text or ""
        is_valid, errors = self.validator.validate(raw_text)
        cleaned_text, pii_types = self.cleaner.clean(raw_text)
        doc_type = self.classifier.classify(cleaned_text, filename=filename)
        metadata = self.extractor.extract(cleaned_text, filename=filename)
        content_hash = self.dedup.fingerprint(cleaned_text)

        return IngestionAgentOutput(
            document_type=doc_type,
            cleaned_text=cleaned_text,
            content_hash=content_hash,
            is_duplicate=content_hash in known_hashes,
            is_valid=is_valid,
            validation_errors=errors,
            extracted_metadata=metadata,
            pii_detected_types=pii_types,
            pages=pages,
        ).model_dump()
