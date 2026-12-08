"""Local Ollama LLM client via HTTP API."""

import httpx

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse


class OllamaClient(BaseLLM):
    provider = "ollama"

    def __init__(self, model: str = "llama3.1:8b", base_url: str | None = None) -> None:
        settings = get_settings()
        self.model = model
        self.base_url = (base_url or settings.OLLAMA_BASE_URL).rstrip("/")

    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        try:
            resp = httpx.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": [{"role": m.role, "content": m.content} for m in messages],
                    "stream": False,
                    "options": {"temperature": temperature, "num_predict": max_tokens},
                },
                timeout=60.0,
            )
            resp.raise_for_status()
            data = resp.json()
            content = data.get("message", {}).get("content", "")
            return LLMResponse(content=content, model=self.model, provider=self.provider)
        except Exception as exc:
            raise LLMProviderError(f"Ollama generation failed: {exc}") from exc
