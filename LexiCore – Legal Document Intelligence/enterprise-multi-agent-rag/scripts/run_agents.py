"""List the configured eight agents without starting external services."""
from src.agents.registry import AGENTS
if __name__=="__main__":
    print("Registered agents:")
    for name,agent in AGENTS.items():print(f"- {name}: {type(agent).__name__}")
