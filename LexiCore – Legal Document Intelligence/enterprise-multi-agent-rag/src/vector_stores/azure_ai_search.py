"""Reusable platform component: azure_ai_search."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'azure_ai_search',"accepted":True,"input":dict(payload)}
