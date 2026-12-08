"""Query intent classification for legal document workflows."""
import re
def classify_query(query:str)->str:
    q=(query or "").lower()
    if re.search(r"compliance|regulation|article \d+",q):return "compliance"
    if re.search(r"risk|prohibited|playbook",q):return "risk"
    if re.search(r"compare|difference|redline",q):return "comparison"
    if re.search(r"deadline|renewal|notice|obligation",q):return "obligation_lookup"
    return "contract_question"
