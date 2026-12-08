from dataclasses import dataclass
from src.domain.legal.clause_extractor import extract_numbered_clauses

@dataclass
class LegalChunk:
    text: str
    clause_number: str | None
    heading_path: list[str]
    chunk_index: int

def chunk_legal_text(text: str, max_chars: int = 1800) -> list[LegalChunk]:
    """Prefer complete numbered clauses; split oversized clauses only at paragraph boundaries."""
    if max_chars < 200:
        raise ValueError("max_chars must be at least 200")
    clauses = extract_numbered_clauses(text)
    units = [(c.number, c.heading, c.text) for c in clauses] if clauses else [(None, "Document", text)]
    output: list[LegalChunk] = []
    for number, heading, body in units:
        paragraphs = body.splitlines(keepends=True)
        current = ""
        for paragraph in paragraphs:
            if current and len(current) + len(paragraph) > max_chars:
                output.append(LegalChunk(current.strip(), number, [heading], len(output)))
                current = ""
            current += paragraph
        if current.strip():
            output.append(LegalChunk(current.strip(), number, [heading], len(output)))
    return output
