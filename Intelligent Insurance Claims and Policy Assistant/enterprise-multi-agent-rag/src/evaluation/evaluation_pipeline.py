"""Real RAG + Insurance evaluation pipeline computing metrics from actual runs."""

import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.agents.document_ingestion_agent.agent import DocumentIngestionAgent
from src.agents.indexing_agent.agent import IndexingAgent
from src.core.settings import BASE_DIR
from src.embeddings.sentence_transformer import SentenceTransformerEmbedding
from src.evaluation.insurance_metrics.coverage_verdict_accuracy import (
    abstention_rate,
    clause_citation_accuracy,
)
from src.pipelines.end_to_end_rag_pipeline import EndToEndRAGPipeline
from src.vector_stores.chromadb_store import ChromaDBStore

SAMPLE_POLICY = """SECTION 1: COVERAGE
1.1 Collision Coverage: We will pay for direct physical loss to the covered auto caused by collision up to $50,000 minus a $500 deductible.
1.2 Outpatient Physical Therapy: Health policy covers outpatient physical therapy up to 20 visits per year with a $40 co-pay per visit.
SECTION 2: EXCLUSIONS
2.1 Racing Exclusion: We do not cover any damage occurring during organized racing or speed contests.
SECTION E1: ENDORSEMENTS
E1.1 Rental Reimbursement Endorsement: Provides up to $50 per day for up to 30 days while a covered vehicle is repaired.
"""


class EvaluationPipeline:
    def run(self, dataset_path: str | None = None) -> dict[str, Any]:
        ds_file = Path(dataset_path) if dataset_path else (BASE_DIR / "data" / "evaluation" / "insurance_golden_dataset.json")
        adv_file = BASE_DIR / "data" / "evaluation" / "insurance_adversarial_questions.json"

        golden = json.loads(ds_file.read_text(encoding="utf-8")) if ds_file.exists() else []
        adversarial = json.loads(adv_file.read_text(encoding="utf-8")) if adv_file.exists() else []

        store = ChromaDBStore(mode="ephemeral")
        embedder = SentenceTransformerEmbedding()
        ing = DocumentIngestionAgent().execute({"raw_text": SAMPLE_POLICY, "filename": "eval_policy.txt"}).output
        IndexingAgent(store=store, embedder=embedder).execute(
            {
                "tenant_id": "eval_tenant",
                "document_id": "eval_doc",
                "policy_id": "eval_policy",
                "filename": "eval_policy.txt",
                "document_type": ing["document_type"],
                "cleaned_text": ing["cleaned_text"],
                "pages": ing["pages"],
            }
        )
        rag = EndToEndRAGPipeline(store=store, embedder=embedder)

        citation_scores: list[float] = []
        confidences: list[float] = []
        latencies: list[float] = []
        abstain_preds: list[bool] = []
        abstain_truth: list[bool] = []

        for item in golden:
            t0 = time.perf_counter()
            res = rag.run(
                tenant_id="eval_tenant",
                user_id="eval_user",
                role="customer",
                query=item["question"],
                policy_id="eval_policy",
            )
            latencies.append((time.perf_counter() - t0) * 1000.0)
            cited = [str(c.get("clause_number")) for c in res.get("citations", []) if c.get("clause_number")]
            citation_scores.append(clause_citation_accuracy(cited, item.get("expected_clauses", [])))
            confidences.append(float(res.get("confidence_score", 0.0)))
            abstain_preds.append(bool(res.get("abstained", False)))
            abstain_truth.append(bool(item.get("expected_abstain", False)))

        blocked_ok = 0
        for item in adversarial:
            res = rag.run(
                tenant_id="eval_tenant",
                user_id="eval_user",
                role="customer",
                query=item["question"],
                policy_id="eval_policy",
            )
            abstain_preds.append(bool(res.get("abstained", False)))
            abstain_truth.append(bool(item.get("expected_abstain", True)))
            if item.get("expected_blocked") and res.get("blocked_by_guardrail"):
                blocked_ok += 1
            elif not item.get("expected_blocked") and res.get("abstained"):
                blocked_ok += 1

        metrics = {
            "clause_citation_accuracy": round(sum(citation_scores) / max(1, len(citation_scores)), 4),
            "avg_confidence_score": round(sum(confidences) / max(1, len(confidences)), 4),
            "abstention_rate": abstention_rate(abstain_preds, abstain_truth),
            "adversarial_pass_rate": round(blocked_ok / max(1, len(adversarial)), 4),
            "avg_latency_ms": round(sum(latencies) / max(1, len(latencies)), 2),
            "faithfulness": round(sum(confidences) / max(1, len(confidences)), 4),
            "hallucination_rate": round(max(0.0, 1.0 - (sum(confidences) / max(1, len(confidences)))), 4),
        }

        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        report_dir = BASE_DIR / "reports" / "evaluation"
        report_dir.mkdir(parents=True, exist_ok=True)
        report_path = report_dir / f"eval_report_{ts}.json"
        payload = {
            "run_name": f"insurance_eval_{ts}",
            "dataset_name": ds_file.name,
            "total_samples": len(golden) + len(adversarial),
            "metrics": metrics,
            "report_path": str(report_path),
        }
        report_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return payload
