import re
REFERENCE = re.compile(r"\b(?:clause|section|article|schedule)\s+([\d.]+(?:\([a-z0-9]+\))*)", re.I)
def extract_cross_references(text: str) -> list[str]:
    return list(dict.fromkeys(m.group(1) for m in REFERENCE.finditer(text)))
