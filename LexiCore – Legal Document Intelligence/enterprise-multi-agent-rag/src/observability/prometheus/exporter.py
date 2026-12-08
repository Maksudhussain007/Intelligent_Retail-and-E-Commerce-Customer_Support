"""Reusable platform component: exporter."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'exporter',"accepted":True,"input":dict(payload)}
