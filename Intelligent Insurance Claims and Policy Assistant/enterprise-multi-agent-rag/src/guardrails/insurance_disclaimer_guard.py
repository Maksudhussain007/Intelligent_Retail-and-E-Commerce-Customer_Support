"""Insurance output guardrails: mandatory disclaimer & no binding decisions (Section 2B)."""

import re

from src.core.constants import INSURANCE_DISCLAIMER


class InsuranceDisclaimerGuard:
    def enforce(self, text: str) -> str:
        cleaned = (text or "").strip()
        if INSURANCE_DISCLAIMER not in cleaned:
            return f"{cleaned}\n\n{INSURANCE_DISCLAIMER}"
        return cleaned


class ClaimDecisionGuard:
    FORBIDDEN_PHRASES = [
        (re.compile(r"\byour claim is (?:officially )?approved\b", re.IGNORECASE), "your claim appears eligible for consideration pending licensed adjuster review"),
        (re.compile(r"\bwe guarantee (?:a )?payout\b", re.IGNORECASE), "estimated payout is subject to final licensed adjuster verification"),
        (re.compile(r"\bbinding coverage decision\b", re.IGNORECASE), "AI-assisted coverage analysis"),
    ]

    def sanitize(self, text: str) -> str:
        res = text or ""
        for pat, replacement in self.FORBIDDEN_PHRASES:
            res = pat.sub(replacement, res)
        return res
