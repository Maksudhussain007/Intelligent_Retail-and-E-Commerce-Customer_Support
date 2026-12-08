"""Anthropic Claude LLM client."""

from src.core.exceptions import LLMProviderError
from src.core.settings import get_settings
from src.llm.base_llm import BaseLLM, LLMMessage, LLMResponse
from src.llm.cost_calculator import calculate_cost_usd


class AnthropicClient(BaseLLM):
    provider = "anthropic"

    def __init__(self, model: str = "claude-3-5-sonnet-latest") -> None:
        settings = get_settings()
        self.model = model
        self.api_key = settings.ANTHROPIC_API_KEY

    def generate(
        self,
        messages: list[LLMMessage],
        temperature: float = 0.1,
        max_tokens: int = 2048,
    ) -> LLMResponse:
        if not self.api_key:
            raise LLMProviderError("ANTHROPIC_API_KEY is not configured.")
        try:
            import anthropic

            client = anthropic.Anthropic(api_key=self.api_key)
            sys_msgs = [m.content for m in messages if m.role == "system"]
            chat_msgs = [{"role": m.role, "content": m.content} for m in messages if m.role != "system"]
            resp = client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                system="\n".join(sys_msgs) if sys_msgs else "",
                messages=chat_msgs,
            )
            content = "".join(b.text for b in resp.content if hasattr(b, "text"))
            pt = getattr(resp.usage, "input_tokens", 0) or 0
            ct = getattr(resp.usage, "output_tokens", 0) or 0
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
            raise LLMProviderError(f"Anthropic generation failed: {exc}") from exc
