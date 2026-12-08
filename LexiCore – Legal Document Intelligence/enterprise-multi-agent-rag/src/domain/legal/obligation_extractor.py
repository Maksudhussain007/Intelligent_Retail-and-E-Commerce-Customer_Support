import re
OBLIGATION = re.compile(r"(?is)(?:shall|must|is required to|will)\s+[^.;]{5,240}")
def extract_obligations(text: str) -> list[str]:
    """Return candidate obligation snippets for reviewer confirmation."""
    return list(dict.fromkeys(m.group(0).strip() for m in OBLIGATION.finditer(text)))
