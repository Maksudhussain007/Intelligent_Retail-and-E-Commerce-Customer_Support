"""Reusable platform component: response_schema."""
def process(payload:dict)->dict:
    if not isinstance(payload,dict):raise TypeError("payload must be a dict")
    return {"component":'response_schema',"accepted":True,"input":dict(payload)}
