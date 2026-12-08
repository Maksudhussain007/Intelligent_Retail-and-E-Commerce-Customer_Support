"""Field-level encryption utilities for sensitive insurance/PII values."""

import base64
import hashlib

from src.core.settings import get_settings

try:
    from cryptography.fernet import Fernet
    _HAS_FERNET = True
except ImportError:
    _HAS_FERNET = False


def _get_fernet():
    if not _HAS_FERNET:
        return None
    settings = get_settings()
    raw_key = settings.ENCRYPTION_KEY or settings.JWT_SECRET_KEY
    digest = hashlib.sha256(raw_key.encode("utf-8")).digest()
    return Fernet(base64.urlsafe_b64encode(digest))


def encrypt_value(plaintext: str) -> str:
    if not plaintext:
        return plaintext
    fernet = _get_fernet()
    if fernet is not None:
        return fernet.encrypt(plaintext.encode("utf-8")).decode("ascii")
    return "b64:" + base64.urlsafe_b64encode(plaintext.encode("utf-8")).decode("ascii")


def decrypt_value(ciphertext: str) -> str:
    if not ciphertext:
        return ciphertext
    if ciphertext.startswith("b64:"):
        return base64.urlsafe_b64decode(ciphertext[4:].encode("ascii")).decode("utf-8")
    fernet = _get_fernet()
    if fernet is not None:
        return fernet.decrypt(ciphertext.encode("ascii")).decode("utf-8")
    return ciphertext
