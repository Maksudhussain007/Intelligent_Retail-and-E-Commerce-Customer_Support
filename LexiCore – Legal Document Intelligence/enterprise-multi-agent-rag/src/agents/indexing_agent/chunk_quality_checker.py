"""Reject empty chunks and identify chunks lacking legal source metadata."""
def check_chunks(chunks:list[dict])->dict:
    empty=[i for i,c in enumerate(chunks) if not str(c.get("text","")).strip()]
    missing=[i for i,c in enumerate(chunks) if not c.get("metadata",{}).get("document_id")]
    return {"valid":not empty,"empty_chunk_indexes":empty,"missing_document_metadata_indexes":missing}
