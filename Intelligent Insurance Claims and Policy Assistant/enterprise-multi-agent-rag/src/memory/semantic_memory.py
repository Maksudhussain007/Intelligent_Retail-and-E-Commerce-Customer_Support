"""Semantic memory for domain facts & entity aliases."""


class SemanticMemory:
    def __init__(self) -> None:
        self._facts: dict[str, dict[str, str]] = {}

    def put_fact(self, tenant_id: str, key: str, value: str) -> None:
        self._facts.setdefault(tenant_id, {})[key] = value

    def get_fact(self, tenant_id: str, key: str) -> str | None:
        return self._facts.get(tenant_id, {}).get(key)
