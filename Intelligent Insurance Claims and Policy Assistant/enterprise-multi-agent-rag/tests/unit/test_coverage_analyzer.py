"""Unit tests for CoverageAnalyzer."""

from src.core.constants import CoverageVerdict
from src.domain.insurance.coverage_analyzer import CoverageAnalyzer


def test_coverage_analyzer_abstains_on_empty_chunks():
    res = CoverageAnalyzer().analyze("Collision on highway", [])
    assert res.verdict == CoverageVerdict.INSUFFICIENT_INFORMATION
    assert "not" in res.disclaimer.lower()


def test_coverage_analyzer_returns_likely_covered_with_citations():
    chunks = [
        {
            "document_name": "AutoPolicy.txt",
            "section": "Section 1",
            "clause_number": "1.1",
            "page_number": 1,
            "chunk_role": "coverage",
            "content": "Covers collision damage to covered auto up to $50,000.",
        }
    ]
    res = CoverageAnalyzer().analyze("Highway collision damage", chunks)
    assert res.verdict == CoverageVerdict.LIKELY_COVERED
    assert len(res.citations) == 1
