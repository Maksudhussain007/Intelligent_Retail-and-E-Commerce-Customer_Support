"""Coverage analyzer combining retrieved coverages, exclusions, endorsements, and citations."""

from typing import Any

from src.core.constants import INSURANCE_DISCLAIMER, CoverageVerdict
from src.domain.insurance.endorsement_resolver import EndorsementResolver
from src.domain.insurance.exclusion_detector import ExclusionDetector
from src.domain.insurance.schemas import ClauseCitationSchema, CoverageAnalysisResult


class CoverageAnalyzer:
    def __init__(self) -> None:
        self.endorsement_resolver = EndorsementResolver()
        self.exclusion_detector = ExclusionDetector()

    def analyze(
        self,
        incident_description: str,
        retrieved_chunks: list[dict[str, Any]],
        missing_info: list[str] | None = None,
    ) -> CoverageAnalysisResult:
        if not retrieved_chunks:
            return CoverageAnalysisResult(
                verdict=CoverageVerdict.INSUFFICIENT_INFORMATION,
                confidence_score=0.2,
                missing_information=missing_info or ["No policy wording or schedule clauses were retrieved."],
                summary="Insufficient policy evidence retrieved to determine coverage.",
                disclaimer=INSURANCE_DISCLAIMER,
            )

        endorsements, base_clauses = self.endorsement_resolver.resolve(retrieved_chunks)
        coverages = [c for c in base_clauses if c.get("chunk_role") in ("coverage", "limit", "general")]
        exclusions = [c for c in base_clauses if c.get("chunk_role") == "exclusion"]
        conditions = [c.get("content", "")[:220] for c in base_clauses if c.get("chunk_role") == "condition"]

        triggered_exclusions = self.exclusion_detector.detect(incident_description, exclusions)

        citations = [
            ClauseCitationSchema(
                document_name=c.get("document_name", "Policy Document"),
                section=c.get("section", "General"),
                clause_number=c.get("clause_number"),
                page_number=int(c.get("page_number", 1)),
                excerpt=(c.get("content") or "")[:240],
                chunk_role=c.get("chunk_role", "general"),
            )
            for c in retrieved_chunks[:8]
        ]

        if triggered_exclusions and coverages:
            verdict = CoverageVerdict.NEEDS_HUMAN_REVIEW
            confidence = 0.58
            summary = (
                "Applicable coverage clauses were found, but one or more potential exclusion clauses "
                "also matched the incident description. Human adjuster review is recommended."
            )
        elif triggered_exclusions:
            verdict = CoverageVerdict.LIKELY_EXCLUDED
            confidence = 0.78
            summary = "An exclusion clause appears to apply to the described incident."
        elif coverages or endorsements:
            verdict = CoverageVerdict.LIKELY_COVERED
            confidence = 0.82
            summary = "Applicable coverage provisions were identified with no triggered exclusions in retrieved clauses."
        else:
            verdict = CoverageVerdict.INSUFFICIENT_INFORMATION
            confidence = 0.40
            summary = "Retrieved clauses do not clearly establish coverage."

        return CoverageAnalysisResult(
            verdict=verdict,
            confidence_score=confidence,
            applicable_coverages=[
                {
                    "section": c.get("section"),
                    "clause_number": c.get("clause_number"),
                    "excerpt": (c.get("content") or "")[:240],
                }
                for c in coverages[:4]
            ],
            applicable_exclusions=triggered_exclusions,
            applicable_endorsements=[
                {
                    "section": e.get("section"),
                    "clause_number": e.get("clause_number"),
                    "overrides_base_wording": True,
                    "excerpt": (e.get("content") or "")[:240],
                }
                for e in endorsements
            ],
            conditions=conditions,
            missing_information=missing_info or [],
            citations=citations,
            summary=summary,
            disclaimer=INSURANCE_DISCLAIMER,
        )
