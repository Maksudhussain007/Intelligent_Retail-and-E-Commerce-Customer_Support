"""Reusable platform component: authentication."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'authentication',"accepted":True,"input":dict(payload)}
