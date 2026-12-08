"""Legal RAG orchestration with mandatory tenant/matter scope and citation validation."""
from src.guardrails.legal_disclaimer_guard import with_disclaimer
from src.guardrails.legal_advice_guard import requires_legal_advice_refusal
from src.guardrails.prompt_injection_guard import contains_injection

async def run_rag(query: str, tenant_id: str, user_id: str, role: str, matter_id: str | None = None) -> dict:
    if not matter_id:
        return {"answer":"Select an authorized matter before asking a question. Cross-matter retrieval is disabled.","citations":[],"validation":{"valid":False,"reason":"Matter scope is required"},"escalation_required":True}
    if contains_injection(query):
        return {"answer":"The request was blocked by the input security guard.","citations":[],"validation":{"valid":False},"escalation_required":False}
    if requires_legal_advice_refusal(query):
        return {"answer":with_disclaimer("I cannot provide legal advice or predict an outcome in a live dispute. I can help locate relevant text in an uploaded document for review by your lawyer."),"citations":[],"validation":{"valid":True},"escalation_required":True}
    state={"query":query,"tenant_id":tenant_id,"user_id":user_id,"role":role,"matter_id":matter_id,"retry_count":0,"execution_trace":[]}
    # Use the full LangGraph graph when installed; keep an equivalent agent pipeline for lightweight local runs.
    try:
        from src.orchestration.langgraph.graph_executor import execute
        graph_result=await execute(state,max_retries=1)
        if "draft_answer" in graph_result or "answer" in graph_result:
            answer=graph_result.get("draft_answer") or graph_result.get("answer") or "Insufficient evidence."
            return {"answer":with_disclaimer(answer),"citations":graph_result.get("citations",[]),"validation":graph_result.get("validation",{"valid":False}),"escalation_required":bool(graph_result.get("escalation_required",False)),"trace":graph_result.get("execution_trace",[])}
    except RuntimeError:
        pass
    try:
        from src.agents.supervisor_agent.agent import SupervisorAgent
        from src.agents.query_understanding_agent.agent import QueryUnderstandingAgent
        from src.agents.retrieval_agent.agent import RetrievalAgent
        from src.agents.reranking_agent.agent import RerankingAgent
        from src.agents.answer_generation_agent.agent import AnswerGenerationAgent
        from src.agents.validation_agent.agent import ValidationAgent
        for agent in (SupervisorAgent(),QueryUnderstandingAgent(),RetrievalAgent(),RerankingAgent()):
            state=agent.run(state)
        state=await AnswerGenerationAgent().run(state)
        state=ValidationAgent().run(state)
        return {"answer":with_disclaimer(state.get("draft_answer","Insufficient evidence.")),"citations":state.get("citations",[]),"validation":state.get("validation",{"valid":False}),"escalation_required":bool(state.get("escalation_required",False)),"trace":state.get("execution_trace",[])}
    except (ImportError,RuntimeError,ConnectionError,ValueError) as exc:
        return {"answer":with_disclaimer(f"Evidence retrieval is currently unavailable ({type(exc).__name__}). Please retry after the knowledge service is available."),"citations":[],"validation":{"valid":False,"reason":"Retrieval unavailable"},"escalation_required":True,"trace":state.get("execution_trace",[])}
