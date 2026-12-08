"""Reusable platform component: exceptions."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'exceptions',"accepted":True,"input":dict(payload)}
