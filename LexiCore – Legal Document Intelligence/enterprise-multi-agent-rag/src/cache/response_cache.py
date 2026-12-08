"""Reusable platform component: response_cache."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'response_cache',"accepted":True,"input":dict(payload)}
