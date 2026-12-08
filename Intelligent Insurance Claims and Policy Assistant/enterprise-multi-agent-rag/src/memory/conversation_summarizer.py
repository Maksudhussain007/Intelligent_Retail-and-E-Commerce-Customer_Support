"""Conversation summarizer keeping context compact."""

from src.utils.text_utils import truncate_text


class ConversationSummarizer:
    def summarize(self, messages: list[dict[str, str]], max_chars: int = 600) -> str:
        if not messages:
            return ""
        parts = [f"{m['role']}: {truncate_text(m['content'], 120)}" for m in messages[-6:]]
        return truncate_text(" | ".join(parts), max_chars=max_chars)
