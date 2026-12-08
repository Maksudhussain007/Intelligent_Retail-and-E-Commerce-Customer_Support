"""Unit tests for deterministic PayoutCalculator."""

from src.domain.insurance.payout_calculator import PayoutCalculator


def test_payout_calculator_deductible_copay_coinsurance_and_limit():
    calc = PayoutCalculator()
    res = calc.calculate(
        claimed_amount=10000.0,
        deductible=500.0,
        co_pay=100.0,
        coinsurance_rate=0.10,
        coverage_limit=8000.0,
    )
    # 10000 - 500 = 9500; - 100 = 9400; - 10% (940) = 8460 -> capped at 8000
    assert res.estimated_payout == 8000.0
    assert res.capped_by_limit is True
    assert res.deductible_applied == 500.0
    assert res.co_pay_applied == 100.0
    assert res.coinsurance_applied == 940.0


def test_payout_calculator_below_deductible_returns_zero():
    res = PayoutCalculator().calculate(claimed_amount=300.0, deductible=500.0, coverage_limit=50000.0)
    assert res.estimated_payout == 0.0
    assert res.deductible_applied == 300.0
