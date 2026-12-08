"""Answer generation agent grounds its prompt in retrieved source text."""
from .context_grounding import build_context
from .citation_generator import generate_citations
class AnswerGenerationAgent:
    async def run(self,state:dict)->dict:
        from src.llm.factory import get_llm
        out=dict(state);chunks=out.get("reranked_chunks",[]);context=build_context(chunks)
        if not context.strip():out["draft_answer"]="The available matter documents do not contain evidence to answer this question.";out["citations"]=[]
        else:
            out["draft_answer"]=await get_llm().generate(f"Question: {out.get('rewritten_query',out.get('query',''))}\nEvidence:\n{context}\nAnswer only from the evidence. Cite each claim by document, version and clause. Abstain when insufficient.",system="You provide preliminary legal document information, not legal advice. Never assert enforceability or guaranteed compliance.")
            out["citations"]=generate_citations(chunks)
        out.setdefault("execution_trace",[]).append({"agent":"Answer Generation","status":"drafted"})
        return out
