"""Exclusion check workflow."""

from src.domain.insurance.exclusion_detector import ExclusionDetector


class ExclusionCheckWorkflow:
    def __init__(self) -> None:
        self.detector = ExclusionDetector()

    def run(self, incident_description: str, exclusion_chunks: list[dict]) -> dict:
        hits = self.detector.detect(incident_description, exclusion_chunks)
        return {"triggered_exclusions": hits}
