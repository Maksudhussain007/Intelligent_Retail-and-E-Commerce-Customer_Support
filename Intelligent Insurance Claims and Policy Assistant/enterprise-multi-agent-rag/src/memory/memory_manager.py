"""Unified memory manager."""

from src.memory.conversation_memory import ConversationMemory
from src.memory.episodic_memory import EpisodicMemory
from src.memory.long_term_memory import LongTermMemory
from src.memory.semantic_memory import SemanticMemory


class MemoryManager:
    def __init__(self) -> None:
        self.conversation = ConversationMemory()
        self.long_term = LongTermMemory()
        self.episodic = EpisodicMemory()
        self.semantic = SemanticMemory()


memory_manager = MemoryManager()
