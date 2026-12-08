"""Typed shared state for all eight cooperating agents."""
from typing import TypedDict,Any
class AgentState(TypedDict,total=False):
    tenant_id:str; user_id:str; role:str; matter_id:str; query:str; intent:str
    task_plan:list[str]; agent_route:list[str]; document_text:str; filename:str; document_id:str
    document_type:str; version:str; content_hash:str; extracted_metadata:dict[str,Any]
    indexed_chunks:list[dict[str,Any]]; query_intent:str; rewritten_query:str
    retrieved_chunks:list[dict[str,Any]]; reranked_chunks:list[dict[str,Any]]
    draft_answer:str; answer:str; citations:list[dict[str,Any]]; validation:dict[str,Any]
    retry_count:int; escalation_required:bool; execution_trace:list[dict[str,Any]]
