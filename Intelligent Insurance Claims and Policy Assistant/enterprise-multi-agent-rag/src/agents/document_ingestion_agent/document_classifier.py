"""Document type classifier, parser, validator, metadata extractor, cleaner, and duplicate detector."""

import re
from typing import Any

from src.core.constants import DocumentType
from src.ingestion.loaders.loader_factory import LoaderFactory
from src.ingestion.preprocessing.deduplication import compute_content_fingerprint
from src.ingestion.preprocessing.pii_redaction import redact_pii
from src.ingestion.preprocessing.text_cleaning import clean_document_text


class DocumentClassifier:
    RULES: dict[DocumentType, tuple[str, ...]] = {
        DocumentType.ENDORSEMENT: ("endorsement", "amends the policy", "attached to and forming part"),
        DocumentType.RIDER: ("rider", "supplemental benefit"),
        DocumentType.POLICY_SCHEDULE: ("declarations", "policy schedule", "policy number", "effective date"),
        DocumentType.POLICY_WORDING: ("insuring agreement", "exclusions", "definitions", "conditions"),
        DocumentType.CLAIM_FORM: ("claim form", "notice of loss", "date of loss", "claimant signature"),
        DocumentType.MEDICAL_REPORT: ("diagnosis", "physician", "hospital", "discharge summary", "patient"),
        DocumentType.POLICE_REPORT: ("police report", "incident report", "officer", "citation number"),
        DocumentType.REPAIR_ESTIMATE: ("repair estimate", "parts", "labor", "body shop"),
        DocumentType.INVOICE: ("invoice", "amount due", "bill to", "receipt"),
    }

    def classify(self, text: str, filename: str = "") -> DocumentType:
        combined = f"{filename} {text[:2500]}".lower()
        for dtype, keywords in self.RULES.items():
            if any(k in combined for k in keywords):
                return dtype
        return DocumentType.POLICY_WORDING


class DocumentParser:
    def parse_file(self, file_path: str):
        return LoaderFactory.load(file_path)


class DocumentValidator:
    def validate(self, text: str) -> tuple[bool, list[str]]:
        errors: list[str] = []
        if not text or not text.strip():
            errors.append("Extracted text is empty (possibly a scanned PDF without OCR).")
        elif len(text.strip()) < 20:
            errors.append("Document text is too short to be a valid insurance document.")
        return len(errors) == 0, errors


class MetadataExtractor:
    POLICY_NUM_RE = re.compile(r"(?:Policy\s*(?:No\.?|Number|#)\s*[:\-]?\s*)([A-Z0-9-]{4,30})", re.IGNORECASE)
    DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

    def extract(self, text: str, filename: str = "") -> dict[str, Any]:
        meta: dict[str, Any] = {"filename": filename}
        m = self.POLICY_NUM_RE.search(text)
        if m:
            meta["policy_number"] = m.group(1).strip()
        dates = self.DATE_RE.findall(text)
        if dates:
            meta["dates_found"] = dates[:5]
        return meta


class ContentCleaner:
    def clean(self, text: str) -> tuple[str, list[str]]:
        cleaned = clean_document_text(text)
        redacted, pii_types = redact_pii(cleaned)
        return redacted, pii_types


class DuplicateDetector:
    def fingerprint(self, text: str) -> str:
        return compute_content_fingerprint(text)


class IngestionManager:
    pass
