from src.domain.legal.playbook_comparator import compare_to_playbook

def test_prohibited_playbook_term_is_reported():
    result=compare_to_playbook("The clause contains unlimited liability",{"positions":{"limitation_of_liability":{"prohibited_terms":["unlimited liability"]}}})
    assert result["match"]=="prohibited"
