"""Reusable platform component: shared_context."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'shared_context',"accepted":True,"input":dict(payload)}
