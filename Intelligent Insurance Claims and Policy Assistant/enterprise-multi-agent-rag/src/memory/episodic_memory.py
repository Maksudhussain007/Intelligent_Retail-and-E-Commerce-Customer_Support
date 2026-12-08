"""Episodic memory recording past agent interaction outcomes per session."""

from typing import Any


class EpisodicMemory:
    def __init__(self) -> None:
        self._episodes: dict[str, list[dict[str, Any]]] = {}

    def record(self, tenant_id: str, user_id: str, episode: dict[str, Any]) -> None:
        self._episodes.setdefault(f"{tenant_id}:{user_id}", []).append(episode)

    def recent(self, tenant_id: str, user_id: str, limit: int = 5) -> list[dict[str, Any]]:
        return self._episodes.get(f"{tenant_id}:{user_id}", [])[-limit:]
