from src.chunking.clause_chunker import chunk_legal_text

def test_chunker_preserves_clause_labels():
    chunks=chunk_legal_text("1.1 Confidentiality\nProtect information.\n1.2 Term\nOne year.")
    assert len(chunks)>=2 and chunks[0].clause_number
