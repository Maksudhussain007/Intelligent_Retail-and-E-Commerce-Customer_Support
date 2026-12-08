"""Clause extraction and classification service."""
from src.domain.legal.clause_extractor import extract_numbered_clauses
from src.domain.legal.clause_classifier import classify_clause

def extract_and_classify(text:str)->list[dict]:
    return [{"number":c.number,"heading":c.heading,"text":c.text,"types":classify_clause(c.text)} for c in extract_numbered_clauses(text)]
