"""Risk aggregation service."""
from src.orchestration.workflows.risk_assessment_workflow import run_risk_assessment

def assess(findings:list[dict],rubric_path:str|None=None)->dict:return run_risk_assessment(findings,rubric_path)
