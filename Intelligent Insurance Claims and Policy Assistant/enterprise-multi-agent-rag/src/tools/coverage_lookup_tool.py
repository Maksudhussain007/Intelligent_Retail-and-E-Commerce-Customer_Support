"""Coverage lookup tool."""

from typing import Any

from src.domain.insurance.coverage_analyzer import CoverageAnalyzer
from src.tools.base_tool import BaseTool


class CoverageLookupTool(BaseTool):
    name = "coverage_lookup"
    description = "Analyze coverage, exclusions, and endorsements from retrieved clauses."

    def __init__(self) -> None:
        self._analyzer = CoverageAnalyzer()

    def run(self, incident_description: str = "", retrieved_chunks: list | None = None, **kwargs: Any) -> dict[str, Any]:
        res = self._analyzer.analyze(
            incident_description=incident_description,
            retrieved_chunks=retrieved_chunks or [],
        )
        return res.model_dump()
