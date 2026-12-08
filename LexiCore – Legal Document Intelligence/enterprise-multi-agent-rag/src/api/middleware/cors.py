"""Reusable platform component: cors."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'cors',"accepted":True,"input":dict(payload)}
