from difflib import SequenceMatcher
def candidate_mappings(requirements: list[dict], clauses: list[dict], threshold: float=0.25) -> list[dict]:
    """Rank lexical candidates only; never emits a compliance verdict."""
    output=[]
    for req in requirements:
        ranked=sorted(((SequenceMatcher(None,req.get("text","").lower(),c.get("text","").lower()).ratio(),c) for c in clauses),key=lambda x:x[0],reverse=True)
        output.append({"requirement_id":req.get("id"),"candidates":[{"similarity":round(score,3),"clause":clause} for score,clause in ranked if score>=threshold],"status":"Needs human review"})
    return output
