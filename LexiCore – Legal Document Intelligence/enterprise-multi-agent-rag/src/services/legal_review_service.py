"""Legal review decision policy; only authorized reviewer roles may finalize findings."""
ALLOWED_ROLES={"legal_reviewer","admin"}
ALLOWED_DECISIONS={"accept","modify","reject","request_more_info"}
def validate_decision(role:str,decision:str,rationale:str)->dict:
    if role not in ALLOWED_ROLES:raise PermissionError("Legal reviewer role required")
    if decision not in ALLOWED_DECISIONS:raise ValueError("Unsupported review decision")
    if not rationale.strip():raise ValueError("Reviewer rationale is required")
    return {"decision":decision,"rationale":rationale.strip(),"finalized_by_human":True}
