"""Reusable platform component: test_latency."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'test_latency',"accepted":True,"input":dict(payload)}
