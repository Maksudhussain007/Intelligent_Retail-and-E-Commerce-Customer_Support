"""Unit tests for Endorsement precedence and CoverageAnalyzer."""

from src.agents.reranking_agent.precedence_resolver import PrecedenceResolver
from src.core.constants import CoverageVerdict
from src.domain.insurance.coverage_analyzer import CoverageAnalyzer


def test_endorsement_precedence_boosts_endorsements():
    chunks = [
        {"id": "1", "content": "Base policy", "score": 0.80, "chunk_role": "coverage", "document_type": "policy_wording"},
        {"id": "2", "content": "Endorsement E1.1", "score": 0.70, "chunk_role": "endorsement", "document_type": "endorsement"},
    ]
    ranked, found = PrecedenceResolver().apply_precedence(chunks, boost=1.35)
    assert found is True
    assert ranked[0]["id"] == "2"


def test_coverage_analyzer_flags_exclusion_for_human_review():
    chunks = [
        {"document_name": "Auto.txt", "section": "S1", "clause_number": "1.1", "page_number": 1, "chunk_role": "coverage", "content": "Collision coverage for vehicle damage."},
        {"document_name": "Auto.txt", "section": "S2", "clause_number": "2.1", "page_number": 2, "chunk_role": "exclusion", "content": "We do not cover organized racing or speed contest damage."},
    ]
    res = CoverageAnalyzer().analyze("Vehicle crashed during organized racing speed contest", chunks)
    assert res.verdict == CoverageVerdict.NEEDS_HUMAN_REVIEW
    assert len(res.applicable_exclusions) == 1
    assert len(res.citations) == 2
