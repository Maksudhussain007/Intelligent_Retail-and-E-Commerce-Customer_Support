"""Password hashing and user credential verification."""

import hashlib
import hmac
import os
import base64

try:
    import bcrypt
    _HAS_BCRYPT = True
except ImportError:
    _HAS_BCRYPT = False


def hash_password(password: str) -> str:
    """Hash a plaintext password using bcrypt (with PBKDF2-SHA256 fallback)."""
    if _HAS_BCRYPT:
        salt = bcrypt.gensalt(rounds=12)
        return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 260_000)
    return "pbkdf2$" + base64.b64encode(salt + dk).decode("ascii")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plaintext password against its stored hash."""
    if not hashed_password:
        return False
    if hashed_password.startswith("pbkdf2$"):
        raw = base64.b64decode(hashed_password.split("$", 1)[1])
        salt, expected = raw[:16], raw[16:]
        actual = hashlib.pbkdf2_hmac("sha256", plain_password.encode("utf-8"), salt, 260_000)
        return hmac.compare_digest(actual, expected)
    if _HAS_BCRYPT:
        return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
    return False
