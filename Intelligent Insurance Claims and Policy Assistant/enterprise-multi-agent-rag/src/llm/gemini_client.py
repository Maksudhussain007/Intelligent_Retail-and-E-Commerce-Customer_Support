"""Google Gemini REST LLM client via httpx."""

import httpx

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse
from src.llm.cost_calculator import calculate_cost_usd


class GeminiClient(BaseLLM):
    provider = "gemini"

    def __init__(self, model: str = "gemini-2.0-flash") -> None:
        settings = get_settings()
        self.model = model
        self.api_key = settings.GEMINI_API_KEY

    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        if not self.api_key:
            raise LLMProviderError("GEMINI_API_KEY is not configured.")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"
        prompt_text = "\n".join(f"{m.role.upper()}: {m.content}" for m in messages)
        payload = {
            "contents": [{"parts": [{"text": prompt_text}]}],
            "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens},
        }
        try:
            resp = httpx.post(url, json=payload, timeout=45.0)
            resp.raise_for_status()
            data = resp.json()
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            return LLMResponse(
                content=text,
                model=self.model,
                provider=self.provider,
                cost_usd=calculate_cost_usd(self.model, 0, 0),
            )
        except Exception as exc:
            raise LLMProviderError(f"Gemini generation failed: {exc}") from exc
