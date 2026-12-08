from src.domain.legal.compliance_mapper import candidate_mappings

def test_compliance_candidates_require_human_review():
    result=candidate_mappings([{"id":"r1","text":"appropriate security measures"}],[{"id":"c1","text":"appropriate security measures shall be implemented"}])
    assert result[0]["status"]=="Needs human review"
    assert result[0]["candidates"]
