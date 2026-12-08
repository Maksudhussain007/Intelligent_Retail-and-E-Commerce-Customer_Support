from datetime import datetime, timezone
from src.guardrails.prompt_injection_guard import contains_injection
from src.guardrails.legal_advice_guard import requires_legal_advice_refusal
from src.guardrails.legal_disclaimer_guard import with_disclaimer

class SupervisorAgent:
    def run(self, s):
        q=s.get("query","")
        intent="legal_advice" if requires_legal_advice_refusal(q) else "contract_question"
        return {"intent":intent,"trace":s.get("trace",[])+[{"agent":"Supervisor","status":"routed","at":datetime.now(timezone.utc).isoformat()}]}
class IngestionAgent:
    def run(self, text):
        from src.chunking.clause_chunker import chunk_legal_text
        return chunk_legal_text(text)
class IndexingAgent:
    def run(self, chunks): return {"chunk_count":len(chunks),"ready":bool(chunks)}
class QueryUnderstandingAgent:
    def run(self, query): return query.strip()
class RetrievalAgent:
    def run(self, store, embedding, tenant_id, matter_id=None): return store.query(embedding,tenant_id=tenant_id,matter_id=matter_id)
class RerankingAgent:
    def run(self, chunks): return sorted(chunks,key=lambda c:c.get("distance",1.0))
class AnswerGenerationAgent:
    async def run(self, llm, query, context):
        return await llm.generate(f"Question: {query}\n\nEvidence:\n{context}\n\nAnswer only from evidence. Cite document and clause for each material claim; abstain if evidence is absent.",system="You provide preliminary legal document information, not legal advice. Never claim enforceability or guaranteed compliance.")
class ValidationAgent:
    def run(self, answer, chunks):
        valid=bool(chunks) and all(c.get("text") for c in chunks)
        return {"valid":valid,"requires_human_review":not valid,"reason":None if valid else "No supporting source evidence"}
