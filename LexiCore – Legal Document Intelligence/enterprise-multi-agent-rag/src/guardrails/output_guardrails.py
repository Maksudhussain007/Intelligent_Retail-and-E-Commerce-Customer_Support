"""Enforce a disclaimer and suppress unsupported definitive legal conclusions."""
import re
from src.guardrails.legal_disclaimer_guard import with_disclaimer
FORBIDDEN=(r"\bis enforceable\b",r"\bwill hold up in court\b",r"\bguaranteed compliant\b")
def validate_output(text:str)->dict:
    hits=[p for p in FORBIDDEN if re.search(p,text or "",re.I)]
    safe="This output requires qualified legal review." if hits else (text or "")
    return {"allowed":not hits,"answer":with_disclaimer(safe),"blocked_patterns":hits}
