"""Multimodal embedding wrapper delegating text portions to BaseEmbedding."""

from src.embeddings.base_embedding import BaseEmbedding
from src.embeddings.sentence_transformer import SentenceTransformerEmbedding


class MultimodalEmbedding(BaseEmbedding):
    def __init__(self, text_embedder: BaseEmbedding | None = None) -> None:
        self.text_embedder = text_embedder or SentenceTransformerEmbedding()
        self.dimension = self.text_embedder.dimension

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self.text_embedder.embed_documents(texts)

    def embed_query(self, text: str) -> list[float]:
        return self.text_embedder.embed_query(text)
