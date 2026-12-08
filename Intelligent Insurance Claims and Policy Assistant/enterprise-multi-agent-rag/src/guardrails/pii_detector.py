"""PII and PHI detectors + sensitive data filter."""

import re

from src.ingestion.preprocessing.pii_redaction import redact_pii


class PIIDetector:
    def detect_and_redact(self, text: str) -> tuple[str, list[str]]:
        return redact_pii(text)


class PHIDetector:
    """Detects Protected Health Information patterns in medical claims."""

    PHI_PATTERNS = {
        "MRN": re.compile(r"\b(?:MRN|Medical Record Number)\s*[:#-]?\s*[A-Z0-9-]{5,15}\b", re.IGNORECASE),
        "ICD10": re.compile(r"\bICD-?10\s*[:#-]?\s*[A-TV-Z][0-9]{2}(?:\.[0-9A-TV-Z]{1,4})?\b", re.IGNORECASE),
    }

    def detect_and_redact(self, text: str) -> tuple[str, list[str]]:
        found: list[str] = []
        res = text
        for label, pat in self.PHI_PATTERNS.items():
            if pat.search(res):
                found.append(label)
                res = pat.sub(f"[REDACTED_{label}]", res)
        return res, found


class SensitiveDataFilter:
    def __init__(self) -> None:
        self.pii = PIIDetector()
        self.phi = PHIDetector()

    def sanitize(self, text: str) -> tuple[str, list[str]]:
        t1, f1 = self.pii.detect_and_redact(text)
        t2, f2 = self.phi.detect_and_redact(t1)
        return t2, f1 + f2
