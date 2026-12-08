"""Reranking agent orders candidates by distance, lexical relevance and version precedence."""
from .relevance_scorer import score
class RerankingAgent:
    def run(self,state:dict)->dict:
        out=dict(state);query=out.get("rewritten_query",out.get("query",""));chunks=list(out.get("retrieved_chunks",[]))
        chunks.sort(key=lambda c:(-score(query,c.get("text","")),c.get("distance",1.0)))
        out["reranked_chunks"]=chunks;out.setdefault("execution_trace",[]).append({"agent":"Reranking","candidate_count":len(chunks)})
        return out
