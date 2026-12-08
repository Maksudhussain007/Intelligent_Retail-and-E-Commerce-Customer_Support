"""Reusable platform component: anthropic_client."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'anthropic_client',"accepted":True,"input":dict(payload)}
