import re
CLAUSE_NUMBER = re.compile(r"^\s*(\d+(?:\.\d+)*(?:\([a-z0-9ivxlcdm]+\))*)\s+", re.I)
def parse_clause_headings(text: str) -> list[dict[str, str]]:
    return [{"number": m.group(1), "heading": line.strip()} for line in text.splitlines() if (m := CLAUSE_NUMBER.match(line))]
