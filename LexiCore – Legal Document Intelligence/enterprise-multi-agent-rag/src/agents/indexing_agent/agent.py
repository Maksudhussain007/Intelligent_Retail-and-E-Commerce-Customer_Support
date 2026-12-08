"""Indexing agent prepares clause-preserving, metadata-enriched chunks."""
from src.chunking.clause_chunker import chunk_legal_text
from .chunking_strategy_selector import select_strategy
from .metadata_enricher import enrich
from .chunk_quality_checker import check_chunks
class IndexingAgent:
    def run(self,state:dict)->dict:
        out=dict(state);strategy=select_strategy(out.get("document_type","contract"));chunks=chunk_legal_text(out.get("document_text","")) if strategy=="legal_clause" else []
        rows=[{"text":c.text,"clause_number":c.clause_number,"heading_path":c.heading_path,"chunk_index":c.chunk_index} for c in chunks]
        if rows and out.get("tenant_id") and out.get("matter_id") and out.get("document_id"):
            rows=enrich(rows,tenant_id=out["tenant_id"],matter_id=out["matter_id"],document_id=out["document_id"],version=out.get("version","1"),document_type=out.get("document_type","contract"))
        out["indexed_chunks"]=rows;out["chunk_quality"]=check_chunks(rows);out.setdefault("execution_trace",[]).append({"agent":"Indexing","chunk_count":len(rows)})
        return out
