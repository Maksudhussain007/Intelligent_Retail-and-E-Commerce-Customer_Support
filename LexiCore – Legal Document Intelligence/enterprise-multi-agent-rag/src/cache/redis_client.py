"""Reusable platform component: redis_client."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'redis_client',"accepted":True,"input":dict(payload)}
