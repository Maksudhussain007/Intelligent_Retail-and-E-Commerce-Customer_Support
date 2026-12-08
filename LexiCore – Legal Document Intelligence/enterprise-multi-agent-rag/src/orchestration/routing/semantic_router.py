"""Reusable platform component: semantic_router."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'semantic_router',"accepted":True,"input":dict(payload)}
