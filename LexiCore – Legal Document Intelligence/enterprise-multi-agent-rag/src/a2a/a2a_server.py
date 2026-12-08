"""Reusable platform component: a2a_server."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'a2a_server',"accepted":True,"input":dict(payload)}
