"""A2A Server, Client, Discovery, TaskManager, and MessageHandler."""

import json
from pathlib import Path
from typing import Any

from src.agents.agent_factory import AgentFactory

AGENT_CARDS_DIR = Path(__file__).resolve().parent / "agent_cards"


class AgentDiscovery:
    def list_cards(self) -> list[dict[str, Any]]:
        cards = []
        for p in sorted(AGENT_CARDS_DIR.glob("*.json")):
            cards.append(json.loads(p.read_text(encoding="utf-8")))
        return cards


class A2ATaskManager:
    def dispatch(self, agent_name: str, payload: dict[str, Any]) -> dict[str, Any]:
        agent = AgentFactory.create(agent_name)
        return agent.execute(payload).model_dump()


class A2AMessageHandler:
    def __init__(self) -> None:
        self.tasks = A2ATaskManager()

    def handle(self, message: dict[str, Any]) -> dict[str, Any]:
        return self.tasks.dispatch(message["target_agent"], message.get("payload", {}))


class A2AServer:
    def __init__(self) -> None:
        self.discovery = AgentDiscovery()
        self.handler = A2AMessageHandler()


class A2AClient:
    def __init__(self, server: A2AServer | None = None) -> None:
        self.server = server or A2AServer()

    def send_task(self, target_agent: str, payload: dict[str, Any]) -> dict[str, Any]:
        return self.server.handler.handle({"target_agent": target_agent, "payload": payload})
