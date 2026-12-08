"""Apply input scope, injection and sensitive-data checks."""
from src.guardrails.topic_validator import is_in_scope
from src.guardrails.prompt_injection_detector import detect_prompt_injection
from src.guardrails.phi_detector import detect_sensitive_patterns,redact_sensitive_patterns

def inspect_input(text:str)->dict:
    injection=detect_prompt_injection(text);sensitive=detect_sensitive_patterns(text)
    return {"allowed":not injection["flagged"],"in_scope":is_in_scope(text),"injection":injection,"sensitive_patterns":sensitive,"redacted_text":redact_sensitive_patterns(text)}
