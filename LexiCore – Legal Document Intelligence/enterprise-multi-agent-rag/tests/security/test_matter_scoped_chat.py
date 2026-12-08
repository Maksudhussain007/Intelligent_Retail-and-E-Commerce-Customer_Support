import asyncio
from src.orchestration.graph import run_rag

def test_chat_refuses_to_search_without_matter_scope():
    result=asyncio.run(run_rag("What does the agreement say?","tenant-1","user-1","business_user",None))
    assert result["escalation_required"] is True
    assert result["citations"]==[]
    assert "Cross-matter retrieval is disabled" in result["answer"]
