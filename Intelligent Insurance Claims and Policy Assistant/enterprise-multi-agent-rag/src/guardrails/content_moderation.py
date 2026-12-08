"""Content moderation, topic validation, document access, and tool permission validators."""

from src.core.exceptions import AuthorizationError
from src.security.rbac import has_permission


class ContentModeration:
    BLOCKED_TERMS = ("self-harm", "bomb making", "terrorist attack")

    def is_safe(self, text: str) -> bool:
        low = (text or "").lower()
        return not any(t in low for t in self.BLOCKED_TERMS)


class TopicValidator:
    INSURANCE_TERMS = (
        "policy", "claim", "coverage", "exclusion", "deductible", "copay", "co-pay",
        "endorsement", "rider", "premium", "eligible", "eligibility", "limit",
        "accident", "damage", "theft", "medical", "hospital", "document", "adjuster",
        "insured", "insurance", "waiting period", "peril",
    )

    def is_in_scope(self, query: str) -> bool:
        low = (query or "").lower()
        return any(t in low for t in self.INSURANCE_TERMS)


class DocumentAccessValidator:
    def validate(self, user_tenant_id: str, doc_tenant_id: str, user_role: str, user_id: str, owner_id: str | None) -> None:
        if user_tenant_id != doc_tenant_id:
            raise AuthorizationError("Cross-tenant document access denied.")
        if user_role == "customer" and owner_id and owner_id != user_id:
            raise AuthorizationError("Customers can only access their own policy documents.")


class ToolPermissionValidator:
    def validate(self, role: str, required_permission: str | None) -> None:
        if required_permission and not has_permission(role, required_permission):
            raise AuthorizationError(f"Role '{role}' cannot invoke tool requiring '{required_permission}'.")
