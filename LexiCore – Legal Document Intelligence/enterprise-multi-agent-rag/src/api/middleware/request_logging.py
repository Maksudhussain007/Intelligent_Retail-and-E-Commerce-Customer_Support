"""Reusable platform component: request_logging."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'request_logging',"accepted":True,"input":dict(payload)}
