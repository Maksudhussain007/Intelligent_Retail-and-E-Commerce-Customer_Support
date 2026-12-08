"""Reusable platform component: connection."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'connection',"accepted":True,"input":dict(payload)}
