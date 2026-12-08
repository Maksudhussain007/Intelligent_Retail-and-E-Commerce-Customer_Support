"""Contract comparison workflow preserving a unified diff for reviewer inspection."""
from src.domain.legal.contract_diff import compare_texts

def run_contract_comparison(previous_text:str,current_text:str)->dict:
    diff=compare_texts(previous_text,current_text)
    return {"changed":bool(diff),"diff":diff,"requires_human_review":True}
