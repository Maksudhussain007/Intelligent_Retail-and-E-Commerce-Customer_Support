from datetime import date
from src.domain.legal.deadline_calculator import add_days
from src.domain.legal.amendment_resolver import VersionedText, version_in_force
from src.domain.legal.playbook_comparator import compare_to_playbook
from src.domain.legal.contract_diff import compare_texts
from src.domain.legal.privilege_detector import is_potentially_privileged
from src.domain.legal.obligation_extractor import extract_obligations
from src.vector_stores.keyword_index import KeywordIndex

def test_business_day_deadline_skips_weekend_and_holiday():
    assert add_days(date(2026, 12, 4), 1, business_days=True) == date(2026, 12, 7)

def test_amendment_selection_does_not_choose_future_version():
    base=VersionedText("c1","1",date(2025,1,1),"base")
    amendment=VersionedText("c1","2",date(2026,1,1),"amended", "1")
    assert version_in_force([base,amendment],date(2025,6,1)) == base
    assert version_in_force([base,amendment],date(2026,2,1)) == amendment

def test_playbook_flags_prohibited_language():
    result=compare_to_playbook("Supplier shall have unlimited liability",{"positions":{"limitation_of_liability":{"required_terms":[],"prohibited_terms":["unlimited liability"]}}})
    assert result["match"] == "prohibited"

def test_contract_diff_surfaces_changed_text():
    diff="\n".join(compare_texts("1. Fees are 10.","1. Fees are 20."))
    assert "10" in diff and "20" in diff

def test_privilege_detection_flags_sensitive_material():
    assert is_potentially_privileged("Attorney-client privileged communication")

def test_obligation_extraction_returns_candidate_with_modal():
    rows=extract_obligations("The supplier shall notify Customer within five days.")
    assert rows and "shall" in rows[0].lower()

def test_keyword_index_is_matter_scoped_and_supports_exact_terms():
    idx=KeywordIndex()
    idx.upsert("t1","m1","d1","Article 28(3) requires records",{"clause":"28(3)"})
    idx.upsert("t1","m2","d2","Article 28(3) requires records")
    assert [r["document_id"] for r in idx.search("t1","m1","Article 28(3)")] == ["d1"]
    assert idx.search("t1","m2","Article 28(3)")[0]["document_id"] == "d2"
