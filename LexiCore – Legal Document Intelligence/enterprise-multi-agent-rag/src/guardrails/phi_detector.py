"""Detect common PII/PHI-like patterns for redaction review; not a complete classifier."""
import re
PATTERNS={"email":r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b","phone":r"\b(?:\+?\d[\d .()/-]{7,}\d)\b","us_ssn":r"\b\d{3}-\d{2}-\d{4}\b","date_of_birth":r"\b(?:DOB|date of birth)\s*[:=]?\s*\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b"}
def detect_sensitive_patterns(text:str)->list[dict]:
    return [{"type":kind,"start":m.start(),"end":m.end()} for kind,pattern in PATTERNS.items() for m in re.finditer(pattern,text or "",re.I)]
def redact_sensitive_patterns(text:str)->str:
    result=text or ""
    for kind,pattern in PATTERNS.items():result=re.sub(pattern,f"[{kind.upper()} REDACTED]",result,flags=re.I)
    return result
