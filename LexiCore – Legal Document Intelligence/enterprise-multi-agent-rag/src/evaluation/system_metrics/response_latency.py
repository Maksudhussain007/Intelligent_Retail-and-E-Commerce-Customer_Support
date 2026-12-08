"""Reusable platform component: response_latency."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'response_latency',"accepted":True,"input":dict(payload)}
