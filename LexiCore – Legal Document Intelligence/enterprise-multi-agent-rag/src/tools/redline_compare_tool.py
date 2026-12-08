"""Line-based contract version comparison tool."""
from src.domain.legal.contract_diff import compare_texts

def compare_versions(previous_text:str,current_text:str)->dict:
    diff=compare_texts(previous_text,current_text)
    return {"changed":bool(diff),"diff":diff,"requires_human_review":True}
