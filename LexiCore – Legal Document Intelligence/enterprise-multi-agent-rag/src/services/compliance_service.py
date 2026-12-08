"""Compliance candidate mapping service; no automatic legal verdict."""
from src.orchestration.workflows.compliance_check_workflow import run_compliance_check

def assess(requirements:list[dict],clauses:list[dict])->dict:return run_compliance_check(requirements,clauses)
