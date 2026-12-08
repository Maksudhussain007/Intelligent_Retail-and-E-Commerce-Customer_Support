"""Attach tenant, matter, document and version metadata to each chunk."""
def enrich(chunks:list[dict],*,tenant_id:str,matter_id:str,document_id:str,version:str,document_type:str)->list[dict]:
    if not all((tenant_id,matter_id,document_id)):raise ValueError("tenant, matter and document identifiers are required")
    return [{**c,"metadata":{**c.get("metadata",{}),"tenant_id":tenant_id,"matter_id":matter_id,"document_id":document_id,"version":version,"document_type":document_type}} for c in chunks]
