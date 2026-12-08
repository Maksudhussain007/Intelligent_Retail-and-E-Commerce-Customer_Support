"""Role-Based Access Control (RBAC) permission matrix."""

from src.core.constants import UserRole

ROLE_PERMISSIONS: dict[str, set[str]] = {
    UserRole.CUSTOMER.value: {
        "policy:read_own",
        "claim:create",
        "claim:read_own",
        "chat:use",
        "document:read_own",
        "document:upload_claim",
        "feedback:create",
    },
    UserRole.CLAIMS_ADJUSTER.value: {
        "policy:read_tenant",
        "claim:read_tenant",
        "claim:analyze",
        "claim:decide",
        "chat:use",
        "document:read_tenant",
        "document:upload_claim",
        "agent:view_trace",
        "feedback:create",
    },
    UserRole.UNDERWRITER.value: {
        "policy:read_tenant",
        "policy:write_tenant",
        "claim:read_tenant",
        "document:read_tenant",
        "document:upload_policy",
        "chat:use",
        "evaluation:view",
        "analytics:view",
    },
    UserRole.ADMIN.value: {
        "policy:read_tenant",
        "policy:write_tenant",
        "claim:read_tenant",
        "claim:analyze",
        "claim:decide",
        "document:read_tenant",
        "document:upload_policy",
        "document:upload_claim",
        "document:delete",
        "chat:use",
        "agent:view_trace",
        "evaluation:run",
        "evaluation:view",
        "analytics:view",
        "admin:manage_users",
        "admin:view_audit",
        "feedback:create",
    },
}


def has_permission(role: str, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, set())
