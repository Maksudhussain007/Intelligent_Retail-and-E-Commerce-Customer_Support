"""Validate that every citation points to a retrieved source chunk."""
def validate_citations(citations:list[dict],chunks:list[dict])->dict:
    valid={(c.get("metadata",{}).get("document_id"),c.get("metadata",{}).get("clause_number"),c.get("id")) for c in chunks}
    invalid=[]
    for cite in citations:
        key=(cite.get("document_id"),cite.get("clause_number"),cite.get("chunk_id"))
        if key not in valid:invalid.append(cite)
    return {"valid":bool(citations) and not invalid,"invalid_citations":invalid,"citation_count":len(citations)}
