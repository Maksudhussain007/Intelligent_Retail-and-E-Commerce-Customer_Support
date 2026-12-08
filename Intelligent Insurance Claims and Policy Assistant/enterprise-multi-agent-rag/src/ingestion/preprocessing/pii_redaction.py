"""PII and PHI redaction for logs, caches, and ingestion preprocessing."""

import re

PII_PATTERNS: dict[str, re.Pattern[str]] = {
    "SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "EMAIL": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "PHONE": re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
    "CREDIT_CARD": re.compile(r"\b(?:\d{4}[-\s]?){3}\d{4}\b"),
    "DOB": re.compile(r"\b(?:DOB|Date of Birth)\s*[:\-]\s*\d{1,4}[-/]\d{1,2}[-/]\d{1,4}\b", re.IGNORECASE),
}


def redact_pii(text: str) -> tuple[str, list[str]]:
    """Redact common PII patterns and return (redacted_text, found_types)."""
    found: list[str] = []
    result = text
    for label, pattern in PII_PATTERNS.items():
        if pattern.search(result):
            found.append(label)
            result = pattern.sub(f"[REDACTED_{label}]", result)
    return result, found
