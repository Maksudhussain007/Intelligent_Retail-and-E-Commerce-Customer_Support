"""Supervisor agent schemas."""

from pydantic import BaseModel, Field

from src.core.constants import IntentType


class SupervisorPlan(BaseModel):
    intent: IntentType
    is_in_scope: bool = True
    tasks: list[str] = Field(default_factory=list)
    route_to: list[str] = Field(default_factory=list)
    refusal_message: str | None = None
