"""Retrieval agent enforces tenant and matter scope before querying a vector store."""
from src.embeddings.sentence_transformer import SentenceTransformerEmbeddings
from src.vector_stores.vector_store_factory import get_vector_store
from .semantic_retriever import retrieve
class RetrievalAgent:
    def run(self,state:dict)->dict:
        out=dict(state);tenant=out.get("tenant_id");matter=out.get("matter_id")
        if not tenant or not matter:raise ValueError("Matter-scoped retrieval is mandatory")
        query=out.get("rewritten_query") or out.get("query","");embedding=SentenceTransformerEmbeddings().embed([query])[0]
        out["retrieved_chunks"]=retrieve(get_vector_store(),embedding,tenant,matter)
        out.setdefault("execution_trace",[]).append({"agent":"Retrieval","candidate_count":len(out["retrieved_chunks"])})
        return out
