"""Candidate evidence mapping tool; always returns preliminary human-review status."""
from src.domain.legal.compliance_mapper import candidate_mappings

def map_requirements(requirements:list[dict],clauses:list[dict])->list[dict]:
    return candidate_mappings(requirements,clauses)
