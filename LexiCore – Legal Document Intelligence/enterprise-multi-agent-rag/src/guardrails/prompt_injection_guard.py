import re
PATTERNS = (r"ignore (?:all )?(?:previous|prior) instructions", r"reveal (?:the )?(?:system prompt|secrets)", r"bypass (?:the )?guardrails")
def contains_injection(text: str) -> bool:
    return any(re.search(p, text, re.I) for p in PATTERNS)
