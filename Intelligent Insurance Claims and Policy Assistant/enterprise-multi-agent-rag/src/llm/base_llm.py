"""Base LLM abstraction and response schema."""

from abc import ABC, abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any


@dataclass
class LLMMessage:
    role: str
    content: str


@dataclass
class LLMResponse:
    content: str
    model: str
    provider: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    cost_usd: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseLLM(ABC):
    provider: str = "base"
    model: str = "unknown"

    def is_configured(self) -> bool:
        """Return True if required credentials or local endpoint are configured."""
        return True

    def configuration_message(self) -> str:
        """Human-readable configuration status without exposing secrets."""
        return f"Provider '{self.provider}' ({self.model}) is configured."

    @abstractmethod
    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        raise NotImplementedError

    def stream(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> Iterator[str]:
        resp = self.generate(messages, temperature=temperature, max_tokens=max_tokens)
        for token in resp.content.split(" "):
            yield token + " "
