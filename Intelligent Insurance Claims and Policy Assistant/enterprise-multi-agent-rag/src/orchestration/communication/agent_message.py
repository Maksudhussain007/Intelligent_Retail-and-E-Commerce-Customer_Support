"""Inter-agent message, bus, event dispatcher, task queue, and shared context."""

from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentMessage:
    sender: str
    recipient: str
    payload: dict[str, Any]
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class MessageBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list[Callable[[AgentMessage], None]]] = defaultdict(list)

    def subscribe(self, topic: str, handler: Callable[[AgentMessage], None]) -> None:
        self._subscribers[topic].append(handler)

    def publish(self, topic: str, message: AgentMessage) -> None:
        for handler in self._subscribers.get(topic, []):
            handler(message)


class EventDispatcher(MessageBus):
    pass


class TaskQueue:
    def __init__(self) -> None:
        self._items: list[dict[str, Any]] = []

    def push(self, task: dict[str, Any]) -> None:
        self._items.append(task)

    def pop(self) -> dict[str, Any] | None:
        return self._items.pop(0) if self._items else None


class SharedContext:
    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)
