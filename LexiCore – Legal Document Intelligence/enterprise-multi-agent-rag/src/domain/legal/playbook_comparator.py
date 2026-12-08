"""Compare extracted clauses against explicit playbook rules without making legal conclusions."""
from src.domain.legal.clause_classifier import classify_clause

def compare_to_playbook(clause_text: str, playbook: dict) -> dict:
    kinds = classify_clause(clause_text)
    positions = playbook.get("positions", {})
    position = positions.get(kinds[0], {}) if kinds else {}
    lower = (clause_text or "").casefold()
    required = [str(x) for x in position.get("required_terms", [])]
    prohibited = [str(x) for x in position.get("prohibited_terms", [])]
    missing = [x for x in required if x.casefold() not in lower]
    present_prohibited = [x for x in prohibited if x.casefold() in lower]
    match = "prohibited" if present_prohibited else "fallback" if missing else "preferred" if position else "undetermined"
    return {"clause_types": kinds, "configured_position": position, "requires_human_review": True,
            "match": match, "missing_terms": missing, "prohibited_terms_found": present_prohibited}
