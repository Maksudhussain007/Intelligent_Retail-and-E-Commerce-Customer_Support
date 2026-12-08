"""Format retrieved source chunks with visible provenance for grounded generation."""
def build_context(chunks:list[dict])->str:
    parts=[]
    for c in chunks:
        m=c.get("metadata",{});parts.append(f"[{m.get('document_name','Document')} v{m.get('version','1')} clause {m.get('clause_number','unknown')} page {m.get('page','unknown')}]\n{c.get('text','')}")
    return "\n\n".join(parts)
