from src.domain.legal.requirement_checker import check_required_terms

def test_missing_requirement_evidence_does_not_claim_compliance():
    result=check_required_terms("",["encryption at rest"])
    assert result["preliminary_status"]=="Needs human review"
    assert result["missing"]==["encryption at rest"]
