"""Azure OpenAI LLM client."""

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse
from src.llm.cost_calculator import calculate_cost_usd


class AzureOpenAIClient(BaseLLM):
    provider = "azure_openai"

    def __init__(self, model: str = "gpt-4o-mini") -> None:
        settings = get_settings()
        self.model = model
        self.api_key = settings.AZURE_OPENAI_API_KEY
        self.endpoint = settings.AZURE_OPENAI_ENDPOINT

    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        if not self.api_key or not self.endpoint:
            raise LLMProviderError("Azure OpenAI credentials are not configured.")
        from openai import AzureOpenAI

        client = AzureOpenAI(
            api_key=self.api_key,
            azure_endpoint=self.endpoint,
            api_version="2024-08-01-preview",
        )
        resp = client.chat.completions.create(
            model=self.model,
            messages=[{"role": m.role, "content": m.content} for m in messages],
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
