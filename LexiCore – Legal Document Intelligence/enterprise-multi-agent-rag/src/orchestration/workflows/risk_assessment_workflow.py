"""Deterministic risk aggregation workflow using configured rubric weights."""
from pathlib import Path
from src.domain.legal.risk_scorer import aggregate_risk

def run_risk_assessment(findings:list[dict],rubric_path:str|None=None)->dict:
    level,score=aggregate_risk(findings,Path(rubric_path) if rubric_path else None)
    return {"rating":str(level),"score":score,"requires_human_review":True}
