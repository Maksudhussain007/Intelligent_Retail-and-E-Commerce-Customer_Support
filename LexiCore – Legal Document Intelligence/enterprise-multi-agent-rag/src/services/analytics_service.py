"""Reusable platform component: analytics_service."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'analytics_service',"accepted":True,"input":dict(payload)}
