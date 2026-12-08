import re
OUTCOME_REQUEST = re.compile(r"\b(will I win|is this enforceable|guarantee.*court|should I sue|what should I plead)\b", re.I)
def requires_legal_advice_refusal(query: str) -> bool:
    return bool(OUTCOME_REQUEST.search(query))
