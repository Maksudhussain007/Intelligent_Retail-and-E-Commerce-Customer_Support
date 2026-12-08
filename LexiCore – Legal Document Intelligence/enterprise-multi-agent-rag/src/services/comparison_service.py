"""Contract comparison service."""
from src.orchestration.workflows.contract_comparison_workflow import run_contract_comparison

def compare(previous_text:str,current_text:str)->dict:return run_contract_comparison(previous_text,current_text)
