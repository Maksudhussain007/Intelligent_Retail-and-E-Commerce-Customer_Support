"""File handling utilities with safe storage naming and extension checks."""

import os
import re
import uuid
from pathlib import Path


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".csv",
    ".xlsx",
    ".json",
    ".html",
    ".png",
    ".jpg",
    ".jpeg",
}


def sanitize_filename(filename: str) -> str:
    base = os.path.basename(filename)
    cleaned = re.sub(r"[^A-Za-z0-9._-]", "_", base)
    return cleaned or "uploaded_file"


def generate_safe_storage_name(original_filename: str) -> str:
    ext = Path(original_filename).suffix.lower()
    return f"{uuid.uuid4().hex}{ext}"


def validate_file_extension(filename: str, allowed: set[str] | None = None) -> bool:
    ext = Path(filename).suffix.lower()
    allowed_set = allowed or ALLOWED_EXTENSIONS
    return ext in allowed_set


def ensure_directory(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p
