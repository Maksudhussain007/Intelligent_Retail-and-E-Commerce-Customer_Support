"""Embedding, indexing, evaluation, scheduled tasks, and dead-letter handlers."""

from src.workers.ingestion_worker import run_ingestion_task


def run_embedding_task(texts: list[str]) -> list[list[float]]:
    from src.embeddings.embedding_factory import EmbeddingFactory

    return EmbeddingFactory.create().embed_documents(texts)


def run_indexing_task(tenant_id: str, document_id: str, actor_user_id: str) -> dict:
    return run_ingestion_task(tenant_id, document_id, actor_user_id)


def run_evaluation_task(dataset_path: str | None = None) -> dict:
    from src.evaluation.evaluation_pipeline import EvaluationPipeline

    return EvaluationPipeline().run(dataset_path=dataset_path)
