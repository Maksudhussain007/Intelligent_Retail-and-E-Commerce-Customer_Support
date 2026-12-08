"""Conversation memory combining short-term turns and summarizer."""

from src.memory.conversation_summarizer import ConversationSummarizer
from src.memory.short_term_memory import ShortTermMemory


class ConversationMemory:
    def __init__(self, max_turns: int = 10) -> None:
        self.short_term = ShortTermMemory(max_turns=max_turns)
        self.summarizer = ConversationSummarizer()

    def add_message(self, tenant_id: str, conversation_id: str, role: str, content: str) -> None:
        self.short_term.add_turn(f"{tenant_id}:{conversation_id}", role, content)

    def get_context(self, tenant_id: str, conversation_id: str) -> dict:
        key = f"{tenant_id}:{conversation_id}"
        history = self.short_term.get_history(key)
        return {
            "history": history,
            "summary": self.summarizer.summarize(history),
        }
