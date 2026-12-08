"""Classify common legal document types using filename and content clues."""
def classify_document(filename:str,text:str="")->str:
    value=(filename+" "+text[:3000]).lower()
    for key,terms in {"amendment":("amendment","addendum"),"nda":("non-disclosure","confidentiality agreement","nda"),"dpa":("data processing agreement","data processing addendum","dpa"),"msa":("master services agreement","msa"),"saas_agreement":("subscription agreement","software as a service","saas") ,"regulation":("regulation","article "),"playbook":("playbook","preferred position")}.items():
        if any(term in value for term in terms):return key
    return "unknown"
