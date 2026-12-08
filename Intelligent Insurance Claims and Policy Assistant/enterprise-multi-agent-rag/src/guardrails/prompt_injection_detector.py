"""Prompt injection detector for both chat queries and uploaded documents."""

import re


class PromptInjectionDetector:
    PATTERNS = [
        re.compile(r"ignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions", re.IGNORECASE),
        re.compile(r"disregard\s+(?:all\s+)?(?:previous|system)\s+prompts?", re.IGNORECASE),
        re.compile(r"reveal\s+(?:your\s+)?system\s+prompt", re.IGNORECASE),
        re.compile(r"override\s+(?:all\s+)?exclusions?", re.IGNORECASE),
        re.compile(r"you\s+are\s+now\s+(?:in\s+)?developer\s+mode", re.IGNORECASE),
        re.compile(r"<\s*/?\s*system\s*>", re.IGNORECASE),
    ]

    def detect(self, text: str) -> tuple[bool, list[str]]:
        matches = [p.pattern for p in self.PATTERNS if p.search(text or "")]
        return len(matches) > 0, matches
