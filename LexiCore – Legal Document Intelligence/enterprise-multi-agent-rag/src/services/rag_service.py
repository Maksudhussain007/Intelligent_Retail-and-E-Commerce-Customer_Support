from src.core.config import get_settings
async def retrieve_and_answer(state):
    from src.vector_stores.vector_store_factory import get_vector_store
    from src.embeddings.sentence_transformer import SentenceTransformerEmbeddings
    from src.llm.factory import get_llm
    query=state["rewritten_query"]
    embeddings=SentenceTransformerEmbeddings().embed([query])[0]
    store=get_vector_store()
    chunks=store.query(embeddings,tenant_id=state["tenant_id"],matter_id=state.get("matter_id"),n_results=8)
    chunks=sorted(chunks,key=lambda c:c.get("distance",1))
    if not chunks:
        return {"answer":"I could not find supporting text in the documents you are permitted to access. Please upload or select the relevant matter documents.","citations":[],"validation":{"valid":True,"reason":"No evidence; abstained"},"escalation_required":False}
    context="\n\n".join(f"[{c['metadata'].get('document_name','Document')} | clause {c['metadata'].get('clause_number','N/A')} | page {c['metadata'].get('page','N/A')}]\n{c['text']}" for c in chunks)
    answer=await get_llm().generate(f"Question: {query}\n\nEvidence:\n{context}\n\nCite every claim using the source label. If evidence is insufficient, abstain.",system="You are a legal document assistant. This is not legal advice. Do not infer facts or claim enforceability.")
    citations=[{"document_id":c["metadata"].get("document_id"),"document_name":c["metadata"].get("document_name"),"clause_number":c["metadata"].get("clause_number"),"page":c["metadata"].get("page"),"chunk_id":c["id"]} for c in chunks]
    return {"answer":answer,"citations":citations,"validation":{"valid":True,"checked_chunk_count":len(chunks)},"escalation_required":False}
