"""Prompt injection detector adapter for user prompts and uploaded document text."""
from src.guardrails.prompt_injection_guard import contains_injection

def detect_prompt_injection(text:str)->dict:
    flagged=contains_injection(text)
    return {"flagged":flagged,"action":"block_and_log" if flagged else "continue"}
