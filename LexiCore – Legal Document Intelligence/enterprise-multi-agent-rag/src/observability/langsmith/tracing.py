"""Reusable platform component: tracing."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'tracing',"accepted":True,"input":dict(payload)}
