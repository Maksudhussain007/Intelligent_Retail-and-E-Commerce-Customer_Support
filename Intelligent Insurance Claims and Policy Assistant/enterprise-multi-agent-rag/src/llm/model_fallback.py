"""Model fallback chain across configured LLM providers."""

from src.core.exceptions import LLMProviderError
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse


class ModelFallbackChain:
    def __init__(self, clients: list[BaseLLM]) -> None:
        self.clients = clients

    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        errors: list[str] = []
        for client in self.clients:
            try:
                return client.generate(messages, temperature=temperature, max_tokens=max_tokens)
            except Exception as exc:
                errors.append(f"{client.provider}: {exc}")
        raise LLMProviderError("All configured LLM providers failed: " + "; ".join(errors))
