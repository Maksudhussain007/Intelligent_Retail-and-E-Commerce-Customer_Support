"""Reusable platform component: settings."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'settings',"accepted":True,"input":dict(payload)}
