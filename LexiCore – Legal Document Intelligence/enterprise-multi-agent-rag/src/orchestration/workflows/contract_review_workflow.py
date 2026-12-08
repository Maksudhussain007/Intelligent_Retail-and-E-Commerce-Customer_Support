"""Deterministic first-pass contract review workflow; attorney approval remains mandatory."""
from src.domain.legal.clause_extractor import extract_numbered_clauses
from src.domain.legal.clause_classifier import classify_clause
from src.domain.legal.obligation_extractor import extract_obligations

def run_contract_review(text:str,document_id:str,version:str="1")->dict:
    clauses=extract_numbered_clauses(text)
    findings=[{"clause_number":c.number,"heading":c.heading,"text":c.text,"types":classify_clause(c.text),"citation":{"document_id":document_id,"version":version,"clause":c.number}} for c in clauses]
    obligations=extract_obligations(text)
    return {"clauses":findings,"obligation_candidates":obligations,"status":"Needs human review","disclaimer":"AI-assisted extraction only; not legal advice."}
