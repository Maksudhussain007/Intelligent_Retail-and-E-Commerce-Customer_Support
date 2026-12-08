from src.domain.legal.contract_diff import compare_texts

def test_diff_contains_changed_values():
    diff="\n".join(compare_texts("Fee is 10", "Fee is 20"))
    assert "10" in diff and "20" in diff
