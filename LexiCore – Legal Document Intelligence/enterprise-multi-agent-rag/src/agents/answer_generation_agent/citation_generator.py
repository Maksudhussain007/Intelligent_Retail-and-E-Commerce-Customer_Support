"""Generate pinpoint citation records from retrieved chunk metadata."""
def generate_citations(chunks:list[dict])->list[dict]:
    citations=[]
    for c in chunks:
        m=c.get("metadata",{})
        if m.get("document_id") and m.get("clause_number"):
            citations.append({"document_id":m["document_id"],"document_name":m.get("document_name"),"version":m.get("version","1"),"clause_number":m["clause_number"],"page":m.get("page"),"chunk_id":c.get("id")})
    return citations
