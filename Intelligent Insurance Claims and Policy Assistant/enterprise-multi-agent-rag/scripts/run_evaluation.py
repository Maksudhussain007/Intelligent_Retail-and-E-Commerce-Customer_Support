"""CLI runner for the RAG & Insurance evaluation pipeline."""

import json

from src.evaluation.evaluation_pipeline import EvaluationPipeline


def main() -> None:
    report = EvaluationPipeline().run()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
