"""OpenAI LLM client."""

from collections.abc import Iterator

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse
from src.llm.cost_calculator import calculate_cost_usd


class OpenAIClient(BaseLLM):
    provider = "openai"

    def __init__(self, model: str | None = None) -> None:
        settings = get_settings()
        self.model = model or settings.LLM_MODEL
        self.api_key = settings.OPENAI_API_KEY

    def _client(self):
        if not self.api_key:
            raise LLMProviderError("OPENAI_API_KEY is not configured.")
        from openai import OpenAI

        return OpenAI(api_key=self.api_key)

    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        client = self._client()
        payload = [{"role": m.role, "content": m.content} for m in messages]
        try:
            resp = client.chat.completions.create(
                model=self.model,
                messages=payload,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            content = resp.choices[0].message.content or ""
            pt = getattr(resp.usage, "prompt_tokens", 0) or 0
            ct = getattr(resp.usage, "completion_tokens", 0) or 0
            return LLMResponse(
                content=content,
                model=self.model,
                provider=self.provider,
                prompt_tokens=pt,
                completion_tokens=ct,
                total_tokens=pt + ct,
                cost_usd=calculate_cost_usd(self.model, pt, ct),
            )
        except Exception as exc:
            raise LLMProviderError(f"OpenAI generation failed: {exc}") from exc

    def stream(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> Iterator[str]:
        client = self._client()
        payload = [{"role": m.role, "content": m.content} for m in messages]
        stream_resp = client.chat.completions.create(
            model=self.model,
            messages=payload,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True,
        )
        for chunk in stream_resp:
            delta = chunk.choices[0].delta.content if chunk.choices else None
            if delta:
                yield delta
