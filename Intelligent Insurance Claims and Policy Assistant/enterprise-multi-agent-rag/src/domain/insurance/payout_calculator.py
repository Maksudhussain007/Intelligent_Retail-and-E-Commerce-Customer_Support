"""Deterministic payout, deductible, co-pay, and coinsurance arithmetic."""

from src.domain.insurance.schemas import PayoutCalculationResult


class PayoutCalculator:
    """Computes insurance payout deterministically; never delegated to an LLM."""

    def calculate(
        self,
        claimed_amount: float,
        deductible: float = 0.0,
        co_pay: float = 0.0,
        coinsurance_rate: float = 0.0,
        coverage_limit: float = 0.0,
    ) -> PayoutCalculationResult:
        claimed = max(0.0, float(claimed_amount))
        ded = max(0.0, float(deductible))
        copay = max(0.0, float(co_pay))
        coins_rate = min(max(0.0, float(coinsurance_rate)), 1.0)
        limit = max(0.0, float(coverage_limit))

        after_deductible = max(0.0, claimed - ded)
        after_copay = max(0.0, after_deductible - copay)
        coinsurance_amount = round(after_copay * coins_rate, 2)
        net_before_limit = max(0.0, round(after_copay - coinsurance_amount, 2))

        capped = False
        if limit > 0.0 and net_before_limit > limit:
            final_payout = round(limit, 2)
            capped = True
        else:
            final_payout = round(net_before_limit, 2)

        return PayoutCalculationResult(
            claimed_amount=round(claimed, 2),
            deductible_applied=round(min(claimed, ded), 2),
            co_pay_applied=round(min(after_deductible, copay), 2),
            coinsurance_applied=coinsurance_amount,
            coverage_limit=round(limit, 2),
            capped_by_limit=capped,
            estimated_payout=final_payout,
            breakdown={
                "gross_claimed": round(claimed, 2),
                "after_deductible": round(after_deductible, 2),
                "after_copay": round(after_copay, 2),
                "coinsurance_deduction": coinsurance_amount,
                "final_estimated_payout": final_payout,
            },
        )
