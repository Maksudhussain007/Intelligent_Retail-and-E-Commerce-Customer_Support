"""Choose clause-aware chunking for legal instruments."""
def select_strategy(document_type:str)->str:
    return "legal_clause" if document_type in {"contract","nda","msa","dpa","saas_agreement","amendment","regulation","playbook"} else "paragraph"
