"""Reusable platform component: tenant."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'tenant',"accepted":True,"input":dict(payload)}
