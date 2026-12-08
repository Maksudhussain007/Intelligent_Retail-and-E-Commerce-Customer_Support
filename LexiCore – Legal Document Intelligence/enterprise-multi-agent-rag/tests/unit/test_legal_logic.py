from datetime import date
from src.domain.legal.deadline_calculator import add_days
from src.domain.legal.clause_extractor import extract_numbered_clauses
from src.domain.legal.clause_classifier import classify_clause
from src.domain.legal.risk_scorer import aggregate_risk
from src.domain.legal.schemas import RiskLevel
from src.domain.legal.amendment_resolver import VersionedText,version_in_force
from src.chunking.clause_chunker import chunk_legal_text

def test_business_day_calculation_skips_weekend(): assert add_days(date(2026,12,4),1,business_days=True)==date(2026,12,7)
def test_extract_numbered_clause(): assert [c.number for c in extract_numbered_clauses("1.1 Confidentiality. Parties protect data.\n2.1 Term. Two years.")]==["1.1","2.1"]
def test_clause_classification(): assert "termination" in classify_clause("Either party may terminate this agreement without cause.")
def test_risk_score_is_deterministic(): assert aggregate_risk([{"risk":"high"},{"risk":"medium"}])==(RiskLevel.MEDIUM,6)
def test_amendment_version_selection():
    versions=[VersionedText("a","1",date(2025,1,1),"old"),VersionedText("b","2",date(2026,1,1),"new")]
    assert version_in_force(versions,date(2026,2,1)).text=="new"
def test_chunking_preserves_clause_numbers():
    chunks=chunk_legal_text("1.1 Confidentiality. " + "A"*220 + "\n2.1 Term. Two years.",max_chars=220)
    assert chunks[0].clause_number=="1.1" and any(c.clause_number=="2.1" for c in chunks)
