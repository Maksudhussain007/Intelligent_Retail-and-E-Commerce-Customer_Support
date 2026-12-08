"""Singleton-style registry instance; exactly eight named agents are exposed."""
from src.agents.agent_registry import AgentRegistry
AGENTS=AgentRegistry().all()
assert len(AGENTS)==8
