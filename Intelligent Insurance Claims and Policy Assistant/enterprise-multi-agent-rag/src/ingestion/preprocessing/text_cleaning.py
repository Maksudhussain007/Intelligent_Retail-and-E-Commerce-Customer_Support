"""Text cleaning utilities for extracted insurance documents."""

import re

from src.utils.text_utils import normalize_whitespace


def clean_document_text(text: str) -> str:
    # Remove page header/footer artifacts like "Page 1 of 12"
    cleaned = re.sub(r"(?im)^\s*page\s+\d+\s+of\s+\d+\s*$", "", text)
    # Remove control characters except newlines and tabs
    cleaned = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", cleaned)
    return normalize_whitespace(cleaned)
