"""Reusable platform component: evaluation."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'evaluation',"accepted":True,"input":dict(payload)}
