"""Deterministic eligibility verification engine."""

from src.domain.insurance.payout_calculator import PayoutCalculator
from src.domain.insurance.schemas import EligibilityCheckInput, EligibilityCheckResult
from src.utils.date_utils import days_between, is_date_within_range


class EligibilityEngine:
    def __init__(self) -> None:
        self.payout_calculator = PayoutCalculator()

    def verify(self, data: EligibilityCheckInput) -> EligibilityCheckResult:
        reasons: list[str] = []

        # 1. Policy active on date of loss
        status_active = data.policy_status.lower() == "active"
        in_term = is_date_within_range(data.incident_date, data.effective_date, data.expiry_date)
        policy_active = status_active and in_term
        if not status_active:
            reasons.append(f"Policy status is '{data.policy_status}', not 'active'.")
        if not in_term:
            reasons.append(
                f"Incident date {data.incident_date.isoformat()} is outside policy term "
                f"({data.effective_date.isoformat()} to {data.expiry_date.isoformat()})."
            )

        # 2. Waiting period check (True means waiting period has been satisfied / NOT blocked)
        days_since_inception = days_between(data.effective_date, data.incident_date)
        waiting_ok = days_since_inception >= data.waiting_period_days
        if not waiting_ok:
            reasons.append(
                f"Incident occurred {days_since_inception} days after effective date, "
                f"before the {data.waiting_period_days}-day waiting period."
            )

        # 3. Reporting deadline check
        reporting_lag = days_between(data.incident_date, data.reported_date)
        reporting_ok = 0 <= reporting_lag <= data.reporting_deadline_days
        if reporting_lag < 0:
            reasons.append("Reported date cannot be earlier than incident date.")
        elif reporting_lag > data.reporting_deadline_days:
            reasons.append(
                f"Claim reported {reporting_lag} days after incident, exceeding "
                f"{data.reporting_deadline_days}-day reporting deadline."
            )

        # 4. Named insured verification
        claimant_norm = data.claimant_name.strip().lower()
        insured_norm = {n.strip().lower() for n in data.named_insureds if n.strip()}
        insured_ok = (claimant_norm in insured_norm) if insured_norm else True
        if not insured_ok:
            reasons.append(f"Claimant '{data.claimant_name}' is not listed among named insured parties.")

        # 5. Limit & payout arithmetic
        payout = self.payout_calculator.calculate(
            claimed_amount=data.claimed_amount,
            deductible=data.deductible,
            co_pay=data.co_pay,
            coinsurance_rate=data.coinsurance_rate,
            coverage_limit=data.coverage_limit,
        )
        within_limit = data.coverage_limit <= 0 or data.claimed_amount <= data.coverage_limit
        if not within_limit:
            reasons.append(
                f"Claimed amount ${data.claimed_amount:,.2f} exceeds policy coverage limit "
                f"${data.coverage_limit:,.2f}; payout capped."
            )

        # 6. Required documents
        docs_ok = data.required_documents_complete
        if not docs_ok:
            reasons.append("One or more required claim documents are missing or invalid.")

        is_eligible = policy_active and waiting_ok and reporting_ok and insured_ok and docs_ok

        return EligibilityCheckResult(
            is_eligible=is_eligible,
            policy_active_on_loss_date=policy_active,
            within_waiting_period=not waiting_ok,
            within_reporting_deadline=reporting_ok,
            within_coverage_limit=within_limit,
            insured_party_verified=insured_ok,
            required_documents_complete=docs_ok,
            payout=payout,
            reasons=reasons,
        )
