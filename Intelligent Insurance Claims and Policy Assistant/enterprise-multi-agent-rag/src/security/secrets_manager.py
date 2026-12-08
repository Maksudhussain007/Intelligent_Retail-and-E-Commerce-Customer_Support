"""Secrets manager abstraction backed by environment/settings."""

import os


class SecretsManager:
    def get_secret(self, key: str, default: str | None = None) -> str | None:
        return os.environ.get(key, default)

    def require_secret(self, key: str) -> str:
        val = os.environ.get(key)
        if not val:
            raise RuntimeError(f"Required secret '{key}' is not configured.")
        return val


secrets_manager = SecretsManager()
