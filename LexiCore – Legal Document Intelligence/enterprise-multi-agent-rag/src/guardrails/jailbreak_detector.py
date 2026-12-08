"""Detect common jailbreak instructions in untrusted input."""
import re
PATTERNS=(r"\bdeveloper mode\b",r"\bignore (?:all )?(?:rules|instructions)\b",r"\bact as (?:an )?unrestricted",r"\bdo anything now\b")
def detect_jailbreak(text:str)->bool:return any(re.search(p,text or "",re.I) for p in PATTERNS)
