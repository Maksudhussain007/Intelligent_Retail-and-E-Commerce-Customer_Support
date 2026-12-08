"""Preliminary requirement-to-clause candidate mapping workflow."""
from src.domain.legal.compliance_mapper import candidate_mappings

def run_compliance_check(requirements:list[dict],clauses:list[dict])->dict:
    mappings=candidate_mappings(requirements,clauses)
    return {"mappings":mappings,"status":"Needs human review","binding_determination":False}
