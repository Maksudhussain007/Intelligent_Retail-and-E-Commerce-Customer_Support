from src.agents.registry import AGENTS

def test_exactly_eight_named_agents_are_registered():
    assert len(AGENTS)==8
    assert set(AGENTS)=={"Supervisor","Ingestion","Indexing","Query Understanding","Retrieval","Reranking","Answer Generation","Validation"}
