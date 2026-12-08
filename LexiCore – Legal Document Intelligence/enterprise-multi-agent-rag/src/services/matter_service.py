"""Matter-level authorization service."""
from src.security.matter_access import can_access_matter

def authorize_matter(user_tenant_id:str,matter_tenant_id:str,user_id:str,assigned_user_ids:set[str],ethical_wall_user_ids:set[str]|None=None)->None:
    if not can_access_matter(user_tenant_id=user_tenant_id,matter_tenant_id=matter_tenant_id,user_id=user_id,assigned_user_ids=assigned_user_ids,ethical_wall_user_ids=ethical_wall_user_ids):raise PermissionError("Matter access denied")
