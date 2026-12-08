import re
from dataclasses import dataclass

CLAUSE_RE = re.compile(r"(?m)^\s*((?:\d+\.)+\d+(?:\([a-zA-Z0-9]+\))*(?:\([ivxlcdm]+\))?)\s+(.+)$")
@dataclass
class ExtractedClause:
    number: str
    heading: str
    text: str

def extract_numbered_clauses(text: str) -> list[ExtractedClause]:
    """Extract numbered clause blocks while retaining their source numbering."""
    matches = list(CLAUSE_RE.finditer(text))
    clauses = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[match.start():end].strip()
        first = block.splitlines()[0]
        clauses.append(ExtractedClause(match.group(1), match.group(2).strip(), block))
    return clauses
