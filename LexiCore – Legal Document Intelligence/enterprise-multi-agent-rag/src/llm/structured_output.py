"""Reusable platform component: structured_output."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'structured_output',"accepted":True,"input":dict(payload)}
