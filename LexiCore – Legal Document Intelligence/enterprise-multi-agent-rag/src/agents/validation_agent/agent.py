"""Validation agent checks evidence availability and citation provenance."""
from .citation_validator import validate_citations
class ValidationAgent:
    def run(self,state:dict)->dict:
        out=dict(state);chunks=out.get("reranked_chunks",[]);check=validate_citations(out.get("citations",[]),chunks)
        valid=bool(chunks) and check["valid"]
        out["validation"]={**check,"valid":valid,"requires_human_review":not valid,"reason":None if valid else "Missing or invalid evidence/citations"}
        out["escalation_required"]=not valid
        out.setdefault("execution_trace",[]).append({"agent":"Validation","valid":valid})
        return out
