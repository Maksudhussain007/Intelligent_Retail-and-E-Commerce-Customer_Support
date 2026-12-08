"""Batch embedding processor."""

from src.embeddings.base_embedding import BaseEmbedding


def embed_in_batches(embedder: BaseEmbedding, texts: list[str], batch_size: int = 32) -> list[list[float]]:
    all_vectors: list[list[float]] = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        all_vectors.extend(embedder.embed_documents(batch))
    return all_vectors
