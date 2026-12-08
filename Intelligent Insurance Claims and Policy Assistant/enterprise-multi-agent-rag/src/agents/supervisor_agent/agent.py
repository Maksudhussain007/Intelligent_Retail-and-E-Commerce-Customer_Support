"""Agent 01: Supervisor Agent."""

from typing import Any

from src.agents.base_agent import BaseAgent
from src.agents.supervisor_agent.agent_router import AgentRouter
from src.agents.supervisor_agent.intent_classifier import IntentClassifier
from src.agents.supervisor_agent.schemas import SupervisorPlan
from src.agents.supervisor_agent.task_planner import TaskPlanner
from src.core.constants import IntentType


class SupervisorAgent(BaseAgent):
    name = "supervisor_agent"

    def __init__(self) -> None:
        self.classifier = IntentClassifier()
        self.planner = TaskPlanner()
        self.router = AgentRouter()

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = str(payload.get("query", ""))
        intent = self.classifier.classify(query)
        in_scope = intent != IntentType.OUT_OF_SCOPE
        tasks = self.planner.plan(query, intent)
        route_to = self.router.route(intent)
        refusal = (
            "I am an Insurance Claims & Policy Assistant and can only help with insurance policies, "
            "coverage analysis, exclusions, claims documentation, and eligibility questions."
            if not in_scope
            else None
        )
        plan = SupervisorPlan(
            intent=intent,
            is_in_scope=in_scope,
            tasks=tasks,
            route_to=route_to,
            refusal_message=refusal,
        )
        return plan.model_dump()
