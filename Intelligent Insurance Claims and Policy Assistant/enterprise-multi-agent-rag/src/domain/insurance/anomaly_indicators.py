"""Anomaly indicators for human adjuster review (never claims definitive fraud)."""


class AnomalyIndicatorDetector:
    """Flags objective anomalies as indicators for human review."""

    def detect(
        self,
        claimed_amount: float,
        coverage_limit: float,
        reporting_lag_days: int,
        days_since_inception: int,
        consistency_issues: list[str],
    ) -> list[str]:
        indicators: list[str] = []
        if days_since_inception <= 7:
            indicators.append("Indicator for human review: Incident occurred within 7 days of policy inception.")
        if reporting_lag_days > 30:
            indicators.append(f"Indicator for human review: Delayed reporting ({reporting_lag_days} days).")
        if coverage_limit > 0 and claimed_amount >= 0.9 * coverage_limit:
            indicators.append("Indicator for human review: Claimed amount is >= 90% of policy limit.")
        for issue in consistency_issues:
            indicators.append(f"Document inconsistency indicator: {issue}")
        return indicators
