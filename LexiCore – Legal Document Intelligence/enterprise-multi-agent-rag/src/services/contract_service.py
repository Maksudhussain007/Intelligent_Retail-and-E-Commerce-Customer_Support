"""Contract domain service orchestration."""
from src.orchestration.workflows.contract_review_workflow import run_contract_review
from src.domain.legal.contract_diff import compare_texts

def review_text(text:str,document_id:str,version:str="1")->dict:return run_contract_review(text,document_id,version)
def compare_text(previous:str,current:str)->list[str]:return compare_texts(previous,current)
