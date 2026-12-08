"""Reusable platform component: token_monitor."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'token_monitor',"accepted":True,"input":dict(payload)}
