"""Role-based tool permission policy; unknown tools are denied by default."""
POLICY={"upload_document":{"business_user","legal_reviewer","compliance_officer","admin"},"review_contract":{"legal_reviewer","admin"},"assess_compliance":{"compliance_officer","admin"},"manage_users":{"admin"},"override_risk":{"legal_reviewer","admin"}}
def is_tool_allowed(role:str,tool_name:str)->bool:return role in POLICY.get(tool_name,set())
def require_tool_permission(role:str,tool_name:str)->None:
    if not is_tool_allowed(role,tool_name):raise PermissionError(f"Role {role!r} cannot use tool {tool_name!r}")
