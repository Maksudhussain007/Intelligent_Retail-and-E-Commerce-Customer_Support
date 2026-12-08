"""Guardrail adapter for potential attorney-client privilege detection."""
from src.domain.legal.privilege_detector import is_potentially_privileged

def inspect_privilege(text:str)->dict:
    flagged=is_potentially_privileged(text)
    return {"flagged":flagged,"action":"restrict_and_escalate" if flagged else "continue_with_standard_controls"}
