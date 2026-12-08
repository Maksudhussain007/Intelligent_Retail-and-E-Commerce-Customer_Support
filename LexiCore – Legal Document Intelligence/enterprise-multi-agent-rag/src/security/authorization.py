"""Reusable platform component: authorization."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'authorization',"accepted":True,"input":dict(payload)}
