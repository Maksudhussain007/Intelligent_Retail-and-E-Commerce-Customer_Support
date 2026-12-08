"""Azure OpenAI embedding provider."""

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.embeddings.base_embedding import BaseEmbedding


class AzureOpenAIEmbedding(BaseEmbedding):
    def __init__(self, deployment_name: str = "text-embedding-3-small", dimension: int = 1536) -> None:
        self.deployment_name = deployment_name
        self.dimension = dimension

    def _client(self):
        settings = get_settings()
        if not settings.AZURE_OPENAI_API_KEY or not settings.AZURE_OPENAI_ENDPOINT:
            raise LLMProviderError("Azure OpenAI credentials are not configured.")
        from openai import AzureOpenAI

        return AzureOpenAI(
            api_key=settings.AZURE_OPENAI_API_KEY,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            api_version="2024-08-01-preview",
        )

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        resp = self._client().embeddings.create(model=self.deployment_name, input=texts)
        return [item.embedding for item in resp.data]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]
