"""Tenant isolation enforcement across DB, vector store, and caches."""

from src.core.exceptions import TenantIsolationError


def assert_same_tenant(actor_tenant_id: str, resource_tenant_id: str, resource_name: str = "resource") -> None:
    if not actor_tenant_id or actor_tenant_id != resource_tenant_id:
        raise TenantIsolationError(f"Tenant isolation violation accessing {resource_name}.")


def tenant_namespace(tenant_id: str, suffix: str = "") -> str:
    clean = tenant_id.replace("-", "_")
    return f"tenant_{clean}_{suffix}" if suffix else f"tenant_{clean}"
