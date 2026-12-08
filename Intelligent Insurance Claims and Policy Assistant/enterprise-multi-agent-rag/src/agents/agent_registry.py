"""Agent registry."""

from src.agents.base_agent import BaseAgent


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, type[BaseAgent]] = {}

    def register(self, name: str, agent_cls: type[BaseAgent]) -> None:
        self._agents[name] = agent_cls

    def get(self, name: str) -> type[BaseAgent] | None:
        return self._agents.get(name)

    def list_agents(self) -> list[str]:
        return sorted(self._agents.keys())


agent_registry = AgentRegistry()
