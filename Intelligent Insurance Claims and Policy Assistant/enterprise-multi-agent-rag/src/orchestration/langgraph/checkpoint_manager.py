"""Checkpoint manager using LangGraph MemorySaver."""

from langgraph.checkpoint.memory import MemorySaver


class CheckpointManager:
    def __init__(self) -> None:
        self.saver = MemorySaver()


checkpoint_manager = CheckpointManager()
