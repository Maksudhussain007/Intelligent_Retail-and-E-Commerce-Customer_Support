"""PII pattern detector backed by the shared sensitive-pattern scanner."""
from src.guardrails.phi_detector import detect_sensitive_patterns

def detect_pii(text:str)->list[dict]:return detect_sensitive_patterns(text)
def contains_pii(text:str)->bool:return bool(detect_pii(text))
