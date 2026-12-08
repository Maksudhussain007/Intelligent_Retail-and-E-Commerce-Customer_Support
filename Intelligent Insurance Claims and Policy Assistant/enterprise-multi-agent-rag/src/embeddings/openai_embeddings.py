"""OpenAI embedding provider."""

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.embeddings.base_embedding import BaseEmbedding


class OpenAIEmbedding(BaseEmbedding):
    def __init__(self, model_name: str = "text-embedding-3-small", dimension: int = 1536) -> None:
        self.model_name = model_name
        self.dimension = dimension

    def _client(self):
        settings = get_settings()
        if not settings.OPENAI_API_KEY:
            raise LLMProviderError("OPENAI_API_KEY is not configured for OpenAI embeddings.")
        from openai import OpenAI

        return OpenAI(api_key=settings.OPENAI_API_KEY)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        client = self._client()
        resp = client.embeddings.create(model=self.model_name, input=texts)
        return [item.embedding for item in resp.data]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]
