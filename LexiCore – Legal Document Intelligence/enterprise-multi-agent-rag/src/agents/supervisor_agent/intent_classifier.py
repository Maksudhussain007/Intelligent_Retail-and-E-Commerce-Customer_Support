"""Classify a request into the platform's supported legal workflows."""
import re
PATTERNS={"compliance_check":r"compliance|regulatory requirement|regulation|gap analysis","contract_comparison":r"compare|redline|difference between versions","risk_review":r"risk|review this contract|playbook deviation","obligation_lookup":r"obligation|deadline|renewal|notice period","clause_extraction":r"extract clauses|list clauses|find clauses","contract_question":r"what does|which clause|does the contract|under this agreement"}
def classify_intent(query:str)->str:
    q=(query or "").lower()
    for intent,pattern in PATTERNS.items():
        if re.search(pattern,q):return intent
    return "out_of_scope"
