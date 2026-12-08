"""Long-term memory storing only non-sensitive user preferences (e.g. language, formatting)."""

from typing import Any


class LongTermMemory:
    ALLOWED_KEYS = {"preferred_language", "response_format", "default_policy_id"}

    def __init__(self) -> None:
        self._prefs: dict[str, dict[str, Any]] = {}

    def set_preference(self, tenant_id: str, user_id: str, key: str, value: Any) -> None:
        if key not in self.ALLOWED_KEYS:
            raise ValueError(f"Long-term memory only stores non-sensitive keys: {self.ALLOWED_KEYS}")
        self._prefs.setdefault(f"{tenant_id}:{user_id}", {})[key] = value

    def get_preferences(self, tenant_id: str, user_id: str) -> dict[str, Any]:
        return dict(self._prefs.get(f"{tenant_id}:{user_id}", {}))
