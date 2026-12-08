"""Safety check for untrusted text."""
import re
PATTERNS=(r"ignore (?:all )?(?:previous|prior) instructions",r"reveal (?:the )?system prompt",r"bypass (?:security|guardrails)")
def inspect_text(text: str) -> dict:
    hits=[p for p in PATTERNS if re.search(p,text or "",re.I)]
    return {"allowed":not hits,"matches":hits,"reason":"suspicious instruction" if hits else "no known pattern"}
