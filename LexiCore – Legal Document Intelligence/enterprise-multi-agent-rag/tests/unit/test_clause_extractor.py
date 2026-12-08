from src.domain.legal.clause_extractor import extract_numbered_clauses

def test_extracts_numbered_clauses():
    clauses=extract_numbered_clauses("1.1 Confidentiality\nEach party shall protect information.\n1.2 Termination\nEither party may terminate.")
    assert len(clauses)==2
    assert clauses[0].number=="1.1"
