"""HuggingFace embedding provider."""

from src.embeddings.sentence_transformer import SentenceTransformerEmbedding


class HuggingFaceEmbedding(SentenceTransformerEmbedding):
    def __init__(self, model_name: str = "BAAI/bge-small-en-v1.5", dimension: int = 384) -> None:
        super().__init__(model_name=model_name, dimension=dimension)
