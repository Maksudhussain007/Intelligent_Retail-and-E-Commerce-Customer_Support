"""Policy lookup tool querying PolicyRepository within tenant scope."""

from typing import Any

from src.tools.base_tool import BaseTool


class PolicyLookupTool(BaseTool):
    name = "policy_lookup"
    description = "Look up policy metadata by policy_id or policy_number within tenant scope."
    required_permission = "policy:read_own"

    def run(self, db=None, tenant_id: str = "", policy_id: str | None = None, policy_number: str | None = None, **kwargs: Any) -> dict[str, Any]:
        if db is None:
            return {"found": False, "error": "Database session not provided."}
        from src.database.repositories.policy_repository import PolicyRepository

        repo = PolicyRepository(db)
        policy = (
            repo.get_by_id(policy_id, tenant_id)
            if policy_id
            else (repo.get_by_number(policy_number, tenant_id) if policy_number else None)
        )
        if not policy:
            return {"found": False}
        return {
            "found": True,
            "id": policy.id,
            "policy_number": policy.policy_number,
            "policy_type": policy.policy_type,
            "status": policy.status,
            "effective_date": policy.effective_date.isoformat(),
            "expiry_date": policy.expiry_date.isoformat(),
            "coverage_limit": policy.coverage_limit,
            "deductible": policy.deductible,
            "co_pay": policy.co_pay,
        }
