"""Embedding factory selecting provider from settings/config."""

from src.core.settings import get_settings
from src.embeddings.azure_openai_embeddings import AzureOpenAIEmbedding
from src.embeddings.base_embedding import BaseEmbedding
from src.embeddings.huggingface_embeddings import HuggingFaceEmbedding
from src.embeddings.openai_embeddings import OpenAIEmbedding
from src.embeddings.sentence_transformer import SentenceTransformerEmbedding


class EmbeddingFactory:
    @classmethod
    def create(cls, provider: str | None = None) -> BaseEmbedding:
        settings = get_settings()
        prov = (provider or settings.EMBEDDING_PROVIDER or "sentence_transformer").lower()
        if prov == "openai":
            return OpenAIEmbedding()
        if prov == "azure_openai":
            return AzureOpenAIEmbedding()
        if prov == "huggingface":
            return HuggingFaceEmbedding()
        return SentenceTransformerEmbedding(model_name=settings.EMBEDDING_MODEL)
