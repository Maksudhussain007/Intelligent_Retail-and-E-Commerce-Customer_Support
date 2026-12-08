"""Stage-specific pipelines: preprocessing, chunking, embedding, indexing, query, retrieval, reranking, generation, validation, reindexing, feedback."""

from typing import Any

from src.agents.answer_generation_agent.agent import AnswerGenerationAgent
from src.agents.indexing_agent.agent import IndexingAgent
from src.agents.query_understanding_agent.agent import QueryUnderstandingAgent
from src.agents.reranking_agent.agent import RerankingAgent
from src.agents.retrieval_agent.agent import RetrievalAgent
from src.agents.validation_agent.agent import ValidationAgent
from src.chunking.chunker_factory import ChunkerFactory
from src.embeddings.embedding_factory import EmbeddingFactory
from src.ingestion.preprocessing.pii_redaction import redact_pii
from src.ingestion.preprocessing.text_cleaning import clean_document_text


class PreprocessingPipeline:
    def run(self, raw_text: str) -> dict[str, Any]:
        cleaned = clean_document_text(raw_text)
        redacted, pii = redact_pii(cleaned)
        return {"cleaned_text": redacted, "pii_detected": pii}


class ChunkingPipeline:
    def run(self, text: str, strategy: str = "clause", metadata: dict | None = None):
        return ChunkerFactory.create(strategy).chunk(text, metadata=metadata)


class EmbeddingPipeline:
    def __init__(self, embedder=None) -> None:
        self.embedder = embedder or EmbeddingFactory.create()

    def run(self, texts: list[str]) -> list[list[float]]:
        return self.embedder.embed_documents(texts)


class IndexingPipeline:
    def __init__(self, store=None, embedder=None) -> None:
        self.agent = IndexingAgent(store=store, embedder=embedder)

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).output


class QueryProcessingPipeline:
    def __init__(self) -> None:
        self.agent = QueryUnderstandingAgent()

    def run(self, query: str, summary: str = "") -> dict[str, Any]:
        return self.agent.execute({"query": query, "conversation_summary": summary}).output


class RetrievalPipeline:
    def __init__(self, store=None, embedder=None) -> None:
        self.agent = RetrievalAgent(store=store, embedder=embedder)

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).output


class RerankingPipeline:
    def __init__(self) -> None:
        self.agent = RerankingAgent()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).output


class GenerationPipeline:
    def __init__(self, llm=None) -> None:
        self.agent = AnswerGenerationAgent(llm=llm)

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).output


class ValidationPipeline:
    def __init__(self) -> None:
        self.agent = ValidationAgent()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        return self.agent.execute(payload).output


class ReindexingPipeline(IndexingPipeline):
    pass


class FeedbackPipeline:
    def record(self, db, tenant_id: str, user_id: str, rating: int, comment: str | None = None, message_id: str | None = None, claim_id: str | None = None):
        from src.database.repositories.feedback_repository import FeedbackRepository

        return FeedbackRepository(db).create_feedback(
            tenant_id=tenant_id,
            user_id=user_id,
            rating=rating,
            comment=comment,
            message_id=message_id,
            claim_id=claim_id,
        )
