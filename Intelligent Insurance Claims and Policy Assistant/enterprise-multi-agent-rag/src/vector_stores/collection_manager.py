"""Tenant-isolated collection and namespace managers."""

from src.core.settings import get_settings
from src.security.tenant_isolation import tenant_namespace


class CollectionManager:
    def __init__(self, prefix: str | None = None) -> None:
        self.prefix = prefix or get_settings().CHROMA_COLLECTION_PREFIX

    def collection_for_tenant(self, tenant_id: str) -> str:
        return f"{self.prefix}_{tenant_namespace(tenant_id)}"


class NamespaceManager:
    @staticmethod
    def for_tenant(tenant_id: str, domain: str = "policies") -> str:
        return tenant_namespace(tenant_id, suffix=domain)
