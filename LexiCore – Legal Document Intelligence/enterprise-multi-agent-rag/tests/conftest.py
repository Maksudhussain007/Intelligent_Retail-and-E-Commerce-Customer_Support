"""Reusable platform component: conftest."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'conftest',"accepted":True,"input":dict(payload)}
