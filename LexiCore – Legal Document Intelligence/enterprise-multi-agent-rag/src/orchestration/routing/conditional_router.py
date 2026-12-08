"""Reusable platform component: conditional_router."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'conditional_router',"accepted":True,"input":dict(payload)}
