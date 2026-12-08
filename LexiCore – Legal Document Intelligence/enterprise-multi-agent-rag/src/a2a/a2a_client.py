"""Reusable platform component: a2a_client."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'a2a_client',"accepted":True,"input":dict(payload)}
