"""Thin runner calling src/evaluation/evaluation_pipeline.py (per Section 2B)."""

from typing import Any


class EvaluationPipelineRunner:
    def run(self, dataset_path: str | None = None) -> dict[str, Any]:
        from src.evaluation.evaluation_pipeline import EvaluationPipeline

        return EvaluationPipeline().run(dataset_path=dataset_path)
