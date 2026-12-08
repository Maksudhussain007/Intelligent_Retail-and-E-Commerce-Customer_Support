"""Metadata filter builder enforcing tenant and policy scope."""

from typing import Any


def build_policy_scope_filter(
    tenant_id: str,
    policy_id: str | None = None,
    allowed_policy_ids: list[str] | None = None,
    document_type: str | None = None,
    chunk_role: str | None = None,
) -> dict[str, Any]:
    filters: dict[str, Any] = {"tenant_id": tenant_id}
    if policy_id:
        filters["policy_id"] = policy_id
    elif allowed_policy_ids is not None:
        filters["policy_id"] = allowed_policy_ids
    if document_type:
        filters["document_type"] = document_type
    if chunk_role:
        filters["chunk_role"] = chunk_role
    return filters
