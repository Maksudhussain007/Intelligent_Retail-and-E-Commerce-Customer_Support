"""Payout calculator tool wrapping deterministic PayoutCalculator."""

from typing import Any

from src.domain.insurance.payout_calculator import PayoutCalculator
from src.tools.base_tool import BaseTool


class PayoutCalculatorTool(BaseTool):
    name = "payout_calculator"
    description = "Compute insurance payout deterministically from claimed amount, deductible, co-pay, coinsurance, and limit."

    def __init__(self) -> None:
        self._calc = PayoutCalculator()

    def run(self, **kwargs: Any) -> dict[str, Any]:
        res = self._calc.calculate(
            claimed_amount=float(kwargs.get("claimed_amount", 0.0)),
            deductible=float(kwargs.get("deductible", 0.0)),
            co_pay=float(kwargs.get("co_pay", 0.0)),
            coinsurance_rate=float(kwargs.get("coinsurance_rate", 0.0)),
            coverage_limit=float(kwargs.get("coverage_limit", 0.0)),
        )
        return res.model_dump()
