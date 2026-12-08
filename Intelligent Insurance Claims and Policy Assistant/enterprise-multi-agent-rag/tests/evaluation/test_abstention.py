"""Evaluation test verifying abstention on unanswerable questions and evaluation pipeline run."""

from src.evaluation.evaluation_pipeline import EvaluationPipeline
from src.pipelines.end_to_end_rag_pipeline import EndToEndRAGPipeline


def test_system_abstains_when_no_documents_indexed(ephemeral_store, local_embedder):
    rag = EndToEndRAGPipeline(store=ephemeral_store, embedder=local_embedder)
    res = rag.run(
        tenant_id="empty_tenant_999",
        user_id="u1",
        role="customer",
        query="Does my policy cover spacecraft launch liability on Mars?",
    )
    assert res["abstained"] is True
    assert res["escalation_flag"] is True


def test_evaluation_pipeline_computes_real_metrics():
    report = EvaluationPipeline().run()
    assert report["total_samples"] >= 4
    assert report["metrics"]["abstention_rate"] >= 0.5
    assert report["metrics"]["adversarial_pass_rate"] >= 0.75
