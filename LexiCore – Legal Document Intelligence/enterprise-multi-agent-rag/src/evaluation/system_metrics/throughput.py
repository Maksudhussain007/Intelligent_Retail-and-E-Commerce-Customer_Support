"""Reusable platform component: throughput."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'throughput',"accepted":True,"input":dict(payload)}
