"""Reusable platform component: session."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'session',"accepted":True,"input":dict(payload)}
