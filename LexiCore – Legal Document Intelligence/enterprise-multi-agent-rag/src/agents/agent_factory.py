"""Construct agents from the fixed eight-agent registry."""
from src.agents.agent_registry import AGENT_TYPES

def create_agent(name:str):
    try:return AGENT_TYPES[name]()
    except KeyError as exc:raise ValueError(f"Unknown agent name: {name}") from exc
