"""Short-term conversation window memory."""

from collections import defaultdict


class ShortTermMemory:
    def __init__(self, max_turns: int = 10) -> None:
        self.max_turns = max_turns
        self._store: dict[str, list[dict[str, str]]] = defaultdict(list)

    def add_turn(self, session_key: str, role: str, content: str) -> None:
        turns = self._store[session_key]
        turns.append({"role": role, "content": content})
        if len(turns) > self.max_turns * 2:
            self._store[session_key] = turns[-(self.max_turns * 2) :]

    def get_history(self, session_key: str) -> list[dict[str, str]]:
        return list(self._store.get(session_key, []))

    def clear(self, session_key: str) -> None:
        self._store.pop(session_key, None)
