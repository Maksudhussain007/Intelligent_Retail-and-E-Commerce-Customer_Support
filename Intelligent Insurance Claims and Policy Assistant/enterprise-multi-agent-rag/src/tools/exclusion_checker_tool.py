"""Exclusion checker tool wrapping ExclusionDetector."""

from typing import Any

from src.domain.insurance.exclusion_detector import ExclusionDetector
from src.tools.base_tool import BaseTool


class ExclusionCheckerTool(BaseTool):
    name = "exclusion_checker"
    description = "Check incident description against policy exclusion clauses."

    def __init__(self) -> None:
        self._detector = ExclusionDetector()

    def run(self, incident_description: str = "", exclusion_chunks: list | None = None, **kwargs: Any) -> dict[str, Any]:
        hits = self._detector.detect(incident_description, exclusion_chunks or [])
        return {"triggered_exclusions": hits}
