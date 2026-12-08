import re
TAXONOMY = {
 "indemnity": (r"indemnif|hold harmless|defend",),
 "limitation_of_liability": (r"limit(?:ation)? of liability|aggregate liability|cap on liability|unlimited liability",),
 "termination": (r"terminat|without cause|for convenience",),
 "confidentiality": (r"confidential|non-disclosure",),
 "data_protection": (r"personal data|data protection|privacy|processor",),
 "governing_law": (r"governing law|governed by the laws",),
 "payment": (r"invoice|payment terms|fees payable",),
 "force_majeure": (r"force majeure|beyond reasonable control",),
}
def classify_clause(text: str) -> list[str]:
    value = text.lower()
    return [name for name, patterns in TAXONOMY.items() if any(re.search(p, value) for p in patterns)] or ["other"]
