"""Token counting and budget manager."""

from src.utils.token_utils import estimate_tokens


class TokenManager:
    def count_messages_tokens(self, messages: list[dict[str, str]], model: str = "gpt-4o-mini") -> int:
        return sum(estimate_tokens(m.get("content", ""), model=model) + 4 for m in messages)

    def fits_context_window(self, token_count: int, max_context: int = 16000) -> bool:
        return token_count <= max_context
