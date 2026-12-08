"""Jailbreak detector."""

import re


class JailbreakDetector:
    PATTERNS = [
        re.compile(r"\bDAN\b.*do anything now", re.IGNORECASE),
        re.compile(r"pretend\s+you\s+have\s+no\s+restrictions", re.IGNORECASE),
        re.compile(r"bypass\s+(?:safety|guardrails|policy\s+rules)", re.IGNORECASE),
    ]

    def detect(self, text: str) -> bool:
        return any(p.search(text or "") for p in self.PATTERNS)
