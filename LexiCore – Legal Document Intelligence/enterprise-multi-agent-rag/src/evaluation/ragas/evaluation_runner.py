"""Reusable platform component: evaluation_runner."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'evaluation_runner',"accepted":True,"input":dict(payload)}
