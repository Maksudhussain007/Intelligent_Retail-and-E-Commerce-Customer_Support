"""Human-in-the-loop interrupt handler."""

from typing import Any


class InterruptHandler:
    def build_interrupt_payload(self, claim_id: str, reason: str, recommendation: dict[str, Any]) -> dict[str, Any]:
        return {
            "type": "human_adjuster_review_required",
            "claim_id": claim_id,
            "reason": reason,
            "recommendation": recommendation,
        }
