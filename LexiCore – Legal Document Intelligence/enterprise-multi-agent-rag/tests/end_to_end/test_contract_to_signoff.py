from src.orchestration.workflows.contract_review_workflow import run_contract_review

def test_contract_review_extracts_evidence_and_requires_human_signoff():
    result=run_contract_review("1.1 Confidentiality\nEach party shall protect confidential information.","doc-1","v1")
    assert result["clauses"]
    assert result["clauses"][0]["citation"]=={"document_id":"doc-1","version":"v1","clause":"1.1"}
    assert result["status"]=="Needs human review"
