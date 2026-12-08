"""Eligibility check tool wrapping deterministic EligibilityEngine."""

from typing import Any

from src.domain.insurance.eligibility_engine import EligibilityEngine
from src.domain.insurance.schemas import EligibilityCheckInput
from src.tools.base_tool import BaseTool


class EligibilityCheckTool(BaseTool):
    name = "eligibility_check"
    description = "Verify deterministic policy eligibility rules for a claim."

    def __init__(self) -> None:
        self._engine = EligibilityEngine()

    def run(self, **kwargs: Any) -> dict[str, Any]:
        payload = EligibilityCheckInput(**kwargs)
        return self._engine.verify(payload).model_dump()
