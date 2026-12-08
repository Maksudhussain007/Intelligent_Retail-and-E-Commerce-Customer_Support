"""Reusable platform component: instrumentation."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'instrumentation',"accepted":True,"input":dict(payload)}
