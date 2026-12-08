"""Restrict assistant scope to legal document and regulatory workflow tasks."""
LEGAL_TERMS={"contract","clause","agreement","obligation","regulation","compliance","liability","termination","indemnity","matter","document","legal"}
def is_in_scope(query:str)->bool:
    words=set((query or "").lower().split())
    return bool(words & LEGAL_TERMS)
