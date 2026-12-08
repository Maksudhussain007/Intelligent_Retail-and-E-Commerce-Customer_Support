"""API key generation and verification for service-to-service calls."""

import hashlib
import hmac
import secrets


def generate_api_key(prefix: str = "ins") -> tuple[str, str]:
    raw = f"{prefix}_{secrets.token_urlsafe(32)}"
    hashed = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return raw, hashed


def verify_api_key(raw_key: str, expected_hash: str) -> bool:
    actual = hashlib.sha256(raw_key.encode("utf-8")).hexdigest()
    return hmac.compare_digest(actual, expected_hash)
