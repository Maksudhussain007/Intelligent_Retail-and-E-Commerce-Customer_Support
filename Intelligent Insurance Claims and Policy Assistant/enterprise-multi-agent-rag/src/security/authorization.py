"""Authorization checks for routes, policies, claims, and tools."""

from src.core.constants import UserRole
from src.core.exceptions import AuthorizationError
from src.security.rbac import has_permission


def require_permission(role: str, permission: str) -> None:
    if not has_permission(role, permission):
        raise AuthorizationError(f"Role '{role}' lacks permission '{permission}'.")


def authorize_policy_access(
    user_id: str,
    user_role: str,
    user_tenant_id: str,
    policy_tenant_id: str,
    policy_owner_id: str | None,
) -> None:
    if user_tenant_id != policy_tenant_id:
        raise AuthorizationError("Cross-tenant policy access denied.")
    if user_role == UserRole.CUSTOMER.value and policy_owner_id != user_id:
        raise AuthorizationError("Customers may only access their own policies.")


def authorize_claim_access(
    user_id: str,
    user_role: str,
    user_tenant_id: str,
    claim_tenant_id: str,
    claimant_user_id: str,
) -> None:
    if user_tenant_id != claim_tenant_id:
        raise AuthorizationError("Cross-tenant claim access denied.")
    if user_role == UserRole.CUSTOMER.value and claimant_user_id != user_id:
        raise AuthorizationError("Customers may only access their own claims.")
