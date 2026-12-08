"""Reusable platform component: locustfile."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'locustfile',"accepted":True,"input":dict(payload)}
