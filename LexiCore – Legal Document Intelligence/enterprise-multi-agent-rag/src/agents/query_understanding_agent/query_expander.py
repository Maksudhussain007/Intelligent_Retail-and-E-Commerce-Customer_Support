"""Expand common legal synonyms while preserving the original query."""
SYNONYMS={"termination for convenience":"termination without cause","indemnify":"hold harmless","personal information":"personal data","renewal":"extension"}
def expand_query(query:str)->str:
    value=query
    for term,alt in SYNONYMS.items():
        if term in query.lower():value+=f" OR {alt}"
    return value
