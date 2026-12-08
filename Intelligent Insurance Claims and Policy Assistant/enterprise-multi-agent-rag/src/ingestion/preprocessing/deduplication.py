"""Content deduplication helpers."""

from src.utils.hashing_utils import sha256_text


def compute_content_fingerprint(text: str) -> str:
    normalized = " ".join(text.lower().split())
    return sha256_text(normalized)


def is_duplicate_content(text: str, known_hashes: set[str]) -> bool:
    return compute_content_fingerprint(text) in known_hashes
