"""Redact common personal identifiers before logs or model prompts."""
from src.guardrails.phi_detector import redact_sensitive_patterns

def filter_sensitive_data(text:str)->str:return redact_sensitive_patterns(text)
